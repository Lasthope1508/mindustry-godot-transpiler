import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsLoadAllProof.gd'

PROOF_KEYS = ['load_all_candidates', 'load_all_meta_skip', 'load_all_duplicate_mapping', 'load_all_steam_success', 'load_all_plugin_outdated', 'load_all_load_errors', 'load_all_state_resolution', 'load_all_abort_cases']

EXPECTED_EXPRS = ['        var candidates = new Seq<Fi>();', '        // Add local mods', '        Seq.with(modDirectory.list())', '        .retainAll(f -> f.extEquals("jar") || f.extEquals("zip") || (f.isDirectory() && Structs.contains(metaFiles, meta -> resolveRoot(f).child(meta).exists())))', '        .each(candidates::add);', '        // Add Steam workshop mods', '        platform.getWorkshopContent(LoadedMod.class)', '        .each(candidates::add);', '        var mapping = new ObjectMap<String, Fi>();', '        var metas = new Seq<ModMeta>();', '        for(Fi file : candidates){', '            ModMeta meta = null;', '                meta = findMeta(resolveRoot(file.isDirectory() ? file : new ZipFi(file)));', '            }catch(Throwable ignored){', '            if(meta == null || meta.name == null) continue;', '            metas.add(meta);', '            mapping.put(meta.internalName, file);', '        var resolved = resolveDependencies(metas);', '        for(var entry : resolved){', '            var file = mapping.get(entry.key);', '            var steam = platform.getWorkshopContent(LoadedMod.class).contains(file);', '            Log.debug("[Mods] Loading mod @", file);', '                LoadedMod mod = loadMod(file, false, entry.value == ModState.enabled);', '                mod.state = entry.value;', '                mods.add(mod);', '                //invalidate ordered mods cache', '                lastOrderedMods = null;', '                if(steam) mod.addSteamID(file.name());', '                if(e instanceof ClassNotFoundException && e.getMessage().contains("mindustry.plugin.Plugin")){', '                    Log.warn("Plugin \'@\' is outdated and needs to be ported to v7! Update its main class to inherit from \'mindustry.mod.Plugin\'.", file.name());', '                }else if(steam){', '                    Log.err("Failed to load mod workshop file @. Skipping.", file);', '                    Log.err("Failed to load mod file @. Skipping.", file);', '        // Resolve the state', '        mods.each(this::updateDependencies);', '        for(var mod : mods){', '            // Skip mods where the state has already been resolved', '            if(mod.state != ModState.enabled) continue;', '            if(!mod.isSupported()){', '                mod.state = ModState.unsupported;', '            }else if(!mod.shouldBeEnabled()){', '                mod.state = ModState.disabled;', '        sortMods();', '        buildFiles();']

INPUT_SYMBOLS = ['source_mods_load_all_state_input.local_files', 'source_mods_load_all_state_input.workshop_files', 'source_mods_load_all_state_input.resolved_entries', 'source_mods_load_all_state_input.initial_mods', 'source_mods_load_all_state_result.ops', 'source_mods_load_all_state_result.candidates', 'source_mods_load_all_state_result.metas', 'source_mods_load_all_state_result.mapping', 'source_mods_load_all_state_result.mods', 'source_mods_load_all_state_result.thrown']


class C08ModsLoadAllTests(unittest.TestCase):
    def test_c08_mods_load_all_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2855']['java_method'], 'Mods.load()')
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2855']['source_symbols'])
        self.assertEqual(ledger['N2855']['godot_owner'], 'SourceModsState.source_mods_load_all_state')
        self.assertEqual(ledger['N2855']['runtime_proof'], '/root/C08ModsLoadAllProof')
        for name in ['test_c08_mods_load_all_registration', 'test_all_c08_mods_load_all_input_evidence_is_exact', 'test_mods_load_all_state', 'test_reference_graph_and_actual_c08_mods_load_all']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2855']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceModsState.source_mods_load_all_state'))
        self.assertTrue(ledger['N2855']['deferred_exprs'])

    def test_all_c08_mods_load_all_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_load_all_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2855']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_load_all_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_mods_skip_mod_loading_state('), state_text.index('static func source_mods_load_all_state('))
        self.assertLess(state_text.index('static func source_mods_load_all_state('), state_text.index('static func source_mods_sort_mods_state('))
        self.assertIn('static func source_mods_load_all_state(local_files: Array, workshop_files: Array, resolved_entries: Array, initial_mods: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_load_all(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsLoadAllProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_LOAD_ALL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
