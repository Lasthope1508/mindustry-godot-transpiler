import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsLoadModProof.gd'

PROOF_KEYS = ['load_mod_no_meta', 'load_mod_duplicate', 'load_mod_overwrite', 'load_mod_gate_closed', 'load_mod_gate_open', 'load_mod_ios_throw', 'load_mod_bad_superclass', 'load_mod_version_settings_log']

EXPECTED_EXPRS = ['    private LoadedMod loadMod(Fi sourceFile, boolean overwrite, boolean initialize) throws Exception{', '        ZipFi rootZip = null;', '            Fi zip = resolveRoot(sourceFile.isDirectory() ? sourceFile : (rootZip = new ZipFi(sourceFile)));', '            ModMeta meta = findMeta(zip);', '            if(meta == null){', '                Log.warn("Mod @ doesn\'t have a \'[mod/plugin].[h]json\' file, skipping.", zip);', '                throw new ModLoadException("Invalid file: No mod.json found.");', '            String camelized = meta.name.replace(" ", "");', '            String mainClass = meta.main == null ? camelized.toLowerCase(Locale.ROOT) + "." + camelized + "Mod" : meta.main;', '            String baseName = meta.name.toLowerCase(Locale.ROOT).replace(" ", "-");', '            var other = mods.find(m -> m.name.equals(baseName));', '            if(other != null){', "                //steam mods can't really be deleted, they need to be unsubscribed", '                if(overwrite && !other.hasSteamID()){', '                    //close the classloader for jar mods', '                    if(!android){', '                        ClassLoaderCloser.close(other.loader);', '                    }else if(other.loader != null){', '                        //Try to remove cache for Android 14 security problem', '                        Fi cacheDir = new Fi(Core.files.getCachePath()).child("mods");', '                        Fi modCacheDir = cacheDir.child(other.file.nameWithoutExtension());', '                        modCacheDir.deleteDirectory();', '                    //close zip file', '                    if(other.root instanceof ZipFi){', '                        other.root.delete();', '                    //delete the old mod directory', '                    if(other.file.isDirectory()){', '                        other.file.deleteDirectory();', '                        other.file.delete();', '                    //unload', '                    mods.remove(other);', '                    throw new ModLoadException("A mod with the name \'" + baseName + "\' is already imported.");', '            ClassLoader loader = null;', '            Mod mainMod;', '            Fi mainFile = zip;', '                mainFile = mainFile.child("classes.dex");', '                String[] path = (mainClass.replace(\'.\', \'/\') + ".class").split("/");', '                for(String str : path){', '                    if(!str.isEmpty()){', '                        mainFile = mainFile.child(str);', "            //make sure the main class exists before loading it; if it doesn't just don't put it there", '            //if the mod is explicitly marked as java, try loading it anyway', '            if(', '                (mainFile.exists() || meta.java) &&', '                !skipModLoading() &&', '                Core.settings.getBool("mod-" + baseName + "-enabled", true) &&', '                Version.isAtLeast(meta.minGameVersion) &&', '                (meta.getMinMajor() >= minJavaModGameVersion || headless || meta.legacyCompatible) &&', '                !meta.isBlacklisted() &&', '                !skipModCode &&', '                initialize', '            ){', '                if(ios){', '                    throw new ModLoadException("Java class mods are not supported on iOS.");', '                loader = platform.loadJar(sourceFile, mainLoader);', '                mainLoader.addChild(loader);', '                Class<?> main = Class.forName(mainClass, true, loader);', '                //detect mods that incorrectly package mindustry in the jar', '                if((main.getSuperclass().getName().equals("mindustry.mod.Plugin") || main.getSuperclass().getName().equals("mindustry.mod.Mod")) &&', '                    main.getSuperclass().getClassLoader() != Mod.class.getClassLoader()){', '                    throw new ModLoadException(', '                        "This mod/plugin has loaded Mindustry dependencies from its own class loader. " +', '                        "You are incorrectly including Mindustry dependencies in the mod JAR - " +', '                        "make sure Mindustry is declared as `compileOnly` in Gradle, and that the JAR is created with `runtimeClasspath`!"', '                    );', '                metas.put(main, meta);', '                mainMod = (Mod)main.getDeclaredConstructor().newInstance();', '                mainMod = null;', '            //all plugins are hidden implicitly', '            if(mainMod instanceof Plugin){', '                meta.hidden = true;', '            //disallow putting a description after the version', '            if(meta.version != null){', "                int line = meta.version.indexOf('\\n');", '                if(line != -1){', '                    meta.version = meta.version.substring(0, line);', '            //skip mod loading if it failed', '            if(skipModLoading()){', '                Core.settings.put("mod-" + baseName + "-enabled", false);', '            if(!headless && Core.settings.getBool("mod-" + baseName + "-enabled", true)){', '                Log.info("Loading mod: @", meta.name);', '            return new LoadedMod(sourceFile, zip, mainMod, loader, meta);', '            //delete root zip file so it can be closed on windows', '            if(rootZip != null) rootZip.delete();', '            throw e;']

INPUT_SYMBOLS = ['source_mods_load_mod_state_input.source', 'source_mods_load_mod_state_input.overwrite', 'source_mods_load_mod_state_input.initialize', 'source_mods_load_mod_state_input.mods', 'source_mods_load_mod_state_input.env', 'source_mods_load_mod_state_result.ops', 'source_mods_load_mod_state_result.thrown', 'source_mods_load_mod_state_result.loaded_mod', 'source_mods_load_mod_state_result.mods_remaining', 'source_mods_load_mod_state_result.settings']


class C08ModsLoadModTests(unittest.TestCase):
    def test_c08_mods_load_mod_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2857']['java_method'], 'Mods.loadMod(Fi,boolean,boolean)')
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2857']['source_symbols'])
        self.assertEqual(ledger['N2857']['godot_owner'], 'SourceModsState.source_mods_load_mod_state')
        self.assertEqual(ledger['N2857']['runtime_proof'], '/root/C08ModsLoadModProof')
        for name in ['test_c08_mods_load_mod_registration', 'test_all_c08_mods_load_mod_input_evidence_is_exact', 'test_mods_load_mod_state', 'test_reference_graph_and_actual_c08_mods_load_mod']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2857']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceModsState.source_mods_load_mod_state'))
        self.assertTrue(ledger['N2857']['deferred_exprs'])

    def test_all_c08_mods_load_mod_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_load_mod_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2857']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_load_mod_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_mods_load_scripts_state('), state_text.index('static func source_mods_load_content_all_state('))
        self.assertLess(state_text.index('static func source_mods_load_content_all_state('), state_text.index('static func source_mods_handle_content_error_state('))
        self.assertIn('static func source_mods_load_content_all_state(ordered_mods: Array, content_types: Array, initial_last_added: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_load_mod(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsLoadModProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_LOAD_MOD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
