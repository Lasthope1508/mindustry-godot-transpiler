import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsLoadContentAllProof.gd'

PROOF_KEYS = ['load_content_class_mods', 'load_content_main_throw', 'load_content_scan_filter', 'load_content_ordered', 'load_content_order_missing_dup', 'load_content_unordered_sort', 'load_content_parse_errors', 'load_content_debug_finish']

EXPECTED_EXPRS = ['        //load class mod content first', '        for(LoadedMod mod : orderedMods()){', "            //hidden mods can't load content", '            if(mod.main != null && !mod.meta.hidden){', '                content.setCurrentMod(mod);', '                mod.main.loadContent();', '        content.setCurrentMod(null);', '            final ContentType type;', '            final Fi file;', '            final LoadedMod mod;', '            public LoadRun(ContentType type, Fi file, LoadedMod mod){', '                this.type = type;', '                this.file = file;', '                this.mod = mod;', '            @Override', '        Seq<LoadRun> runs = new Seq<>();', '        for(LoadedMod mod : orderedMods()){', '            Seq<LoadRun> unorderedContent = new Seq<>();', '            ObjectMap<String, LoadRun> orderedContent = new ObjectMap<>();', '            String[] contentOrder = mod.meta.contentOrder;', '            ObjectSet<String> orderSet = contentOrder == null ? null : ObjectSet.with(contentOrder);', '            if(mod.root.child("content").exists()){', '                Fi contentRoot = mod.root.child("content");', '                for(ContentType type : ContentType.all){', '                    String lower = type.name().toLowerCase(Locale.ROOT);', '                    Fi folder = contentRoot.child(lower + (lower.endsWith("s") ? "" : "s"));', '                    if(folder.exists()){', '                        for(Fi file : folder.findAll(f -> f.extension().equals("json") || f.extension().equals("hjson"))){', '                            //if this is part of the ordered content, put it aside to be dealt with later', '                            if(orderSet != null && orderSet.contains(file.nameWithoutExtension())){', '                                orderedContent.put(file.nameWithoutExtension(), new LoadRun(type, file, mod));', '                                unorderedContent.add(new LoadRun(type, file, mod));', '            //ordered content will be loaded first, if it exists', '            if(contentOrder != null){', '                for(String contentName : contentOrder){', '                    LoadRun run = orderedContent.get(contentName);', '                    if(run != null){', '                        runs.add(run);', '                        Log.warn("Cannot find content defined in contentOrder: @", contentName);', '            //unordered content is sorted alphabetically per mod', '            runs.addAll(unorderedContent.sort());', '        for(LoadRun l : runs){', '            Content current = content.getLastAdded();', '                //this binds the content but does not load it entirely', '                Content loaded = parser.parse(l.mod, l.file.nameWithoutExtension(), l.file.readString("UTF-8"), l.file, l.type);', '                Log.debug("[@] Loaded \'@\'.", l.mod.meta.name, (loaded instanceof UnlockableContent u ? u.localizedName : loaded));', '                if(current != content.getLastAdded() && content.getLastAdded() != null){', '                    parser.markError(content.getLastAdded(), l.mod, l.file, e);', '                    ErrorContent error = new ErrorContent();', '                    parser.markError(error, l.mod, l.file, e);', '        //this finishes parsing content fields', '        parser.finishParsing();', '        Events.fire(new ModContentLoadEvent());']

INPUT_SYMBOLS = ['source_mods_load_content_all_state_input.ordered_mods', 'source_mods_load_content_all_state_input.content_types', 'source_mods_load_content_all_state_input.initial_last_added', 'source_mods_load_content_all_state_result.ops', 'source_mods_load_content_all_state_result.runs', 'source_mods_load_content_all_state_result.thrown', 'source_mods_load_content_all_state_result.current_mod']


class C08ModsLoadContentAllTests(unittest.TestCase):
    def test_c08_mods_load_content_all_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2856']['java_method'], 'Mods.loadContent()')
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2856']['source_symbols'])
        self.assertEqual(ledger['N2856']['godot_owner'], 'SourceModsState.source_mods_load_content_all_state')
        self.assertEqual(ledger['N2856']['runtime_proof'], '/root/C08ModsLoadContentAllProof')
        for name in ['test_c08_mods_load_content_all_registration', 'test_all_c08_mods_load_content_all_input_evidence_is_exact', 'test_mods_load_content_all_state', 'test_reference_graph_and_actual_c08_mods_load_content_all']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2856']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceModsState.source_mods_load_content_all_state'))
        self.assertTrue(ledger['N2856']['deferred_exprs'])

    def test_all_c08_mods_load_content_all_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_load_content_all_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2856']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_load_content_all_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_mods_load_scripts_state('), state_text.index('static func source_mods_load_content_all_state('))
        self.assertLess(state_text.index('static func source_mods_load_content_all_state('), state_text.index('static func source_mods_handle_content_error_state('))
        self.assertIn('static func source_mods_load_content_all_state(ordered_mods: Array, content_types: Array, initial_last_added: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_load_content_all(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsLoadContentAllProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_LOAD_CONTENT_ALL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
