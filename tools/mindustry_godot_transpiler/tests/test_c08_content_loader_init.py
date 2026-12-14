import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderInitProof.gd'

PROOF_KEYS = ['content_loader_init_ops', 'content_loader_init_no_logic_vars', 'content_loader_init_init_before_post_init', 'content_loader_init_fire_last', 'content_loader_init_keys', 'content_loader_init_repeatable', 'content_loader_init_op_count', 'content_loader_init_not_empty']

EXPECTED_EXPRS = ['        initialize(Content::init);', '        initialize(Content::postInit);', '        if(logicVars != null) logicVars.init();', '        Events.fire(new ContentInitEvent());']

INPUT_SYMBOLS = ['source_content_loader_init_state_input.logic_vars_present', 'source_content_loader_init_state_result.ops']


class C08ContentLoaderInitTests(unittest.TestCase):
    def test_c08_content_loader_init_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentLoader.init()', ledger['N2776']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2776']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_content_loader_init_state', ledger['N2776']['godot_owner'])
        self.assertIn('/root/C08ContentLoaderInitProof', ledger['N2776']['runtime_proof'])
        for name in ['test_c08_content_loader_init_registration', 'test_all_c08_content_loader_init_input_evidence_is_exact', 'test_content_loader_init_state', 'test_reference_graph_and_actual_c08_content_loader_init']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2776']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_init_state'))
        self.assertTrue(ledger['N2776']['deferred_exprs'])

    def test_all_c08_content_loader_init_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_init_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2776']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_loader_init_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_content_loader_init_state(logic_vars_present: bool) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_content_loader_init_state("),
            state.index("static func source_content_loader_get_last_added_state("),
        )
        self.assertLess(
            state.index("static func source_content_loader_log_content_state("),
            state.index("static func source_content_loader_init_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_init(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderInitProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_INIT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
