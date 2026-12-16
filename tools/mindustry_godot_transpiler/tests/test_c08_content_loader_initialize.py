import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderInitializeProof.gd'

PROOF_KEYS = ['init_already_returns_early', 'init_iterates_type_order', 'init_mod_error_continues', 'init_vanilla_throws_wrapped', 'init_added_after_complete', 'init_not_added_on_throw', 'init_empty_map_adds', 'init_called_count']

EXPECTED_EXPRS = ['    private void initialize(Cons<Content> callable){', '        if(initialization.contains(callable)) return;', '        for(ContentType type : ContentType.all){', '            for(Content content : contentMap[type.ordinal()]){', '                    callable.get(content);', '                    if(content.minfo.mod != null){', '                        Log.err(e);', '                        mods.handleContentError(content, e);', '        initialization.add(callable);']

INPUT_SYMBOLS = ['source_content_loader_initialize_state_input.callable', 'source_content_loader_initialize_state_input.already_initialized', 'source_content_loader_initialize_state_input.content_map', 'source_content_loader_initialize_state_result.ops', 'source_content_loader_initialize_state_result.throws', 'source_content_loader_initialize_state_result.error', 'source_content_loader_initialize_state_result.added', 'source_content_loader_initialize_state_result.called']


class ContentLoaderInitializeTests(unittest.TestCase):
    def test_c08_content_loader_initialize_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentLoader.initialize(Cons<Content>)', ledger['N2812']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2812']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_content_loader_initialize_state', ledger['N2812']['godot_owner'])
        self.assertIn('/root/C08ContentLoaderInitializeProof', ledger['N2812']['runtime_proof'])
        for name in ['test_c08_content_loader_initialize_registration', 'test_all_c08_content_loader_initialize_input_evidence_is_exact', 'test_content_loader_initialize_state', 'test_reference_graph_and_actual_c08_content_loader_initialize']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2812']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_initialize_state'))
        self.assertTrue(ledger['N2812']['deferred_exprs'])

    def test_all_c08_content_loader_initialize_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_initialize_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2812']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_loader_initialize_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_loader_load_state('), state_text.index('static func source_content_loader_initialize_state('))
        self.assertLess(state_text.index('static func source_content_loader_initialize_state('), state_text.index('static func source_content_loader_load_colors_state('))
        self.assertIn('static func source_content_loader_initialize_state(callable: Variant, already_initialized: bool, content_map: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_initialize(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderInitializeProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_INITIALIZE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
