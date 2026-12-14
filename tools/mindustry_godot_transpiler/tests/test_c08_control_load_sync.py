import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameHeadlessState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ControlLoadSyncProof.gd'

PROOF_KEYS = ['control_load_sync_ops', 'control_load_sync_single_op', 'control_load_sync_op_name', 'control_load_sync_repeatable', 'control_load_sync_no_extra_keys', 'control_load_sync_op_is_array', 'control_load_sync_op_len', 'control_load_sync_not_empty']

EXPECTED_EXPRS = ['    public void loadSync(){', '        createPlayer();']

INPUT_SYMBOLS = ['source_control_load_sync_state_result.ops']


class C08ControlLoadSyncTests(unittest.TestCase):
    def test_c08_control_load_sync_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Control.loadSync()', ledger['N2774']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2774']['source_symbols'])
        self.assertIn('SourceGameHeadlessState.source_control_load_sync_state', ledger['N2774']['godot_owner'])
        self.assertIn('/root/C08ControlLoadSyncProof', ledger['N2774']['runtime_proof'])
        for name in ['test_c08_control_load_sync_registration', 'test_all_c08_control_load_sync_input_evidence_is_exact', 'test_control_load_sync_state', 'test_reference_graph_and_actual_c08_control_load_sync']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2774']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceGameHeadlessState.source_control_load_sync_state'))
        self.assertTrue(ledger['N2774']['deferred_exprs'])

    def test_all_c08_control_load_sync_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameHeadlessState.source_control_load_sync_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Control.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2774']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_control_load_sync_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_control_load_sync_state() -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_control_load_sync_state("),
            state.index("static func source_control_check_auto_unlocks_state("),
        )
        self.assertLess(
            state.index("static func source_control_place_land_build_state("),
            state.index("static func source_control_load_sync_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_control_load_sync(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ControlLoadSyncProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTROL_LOAD_SYNC_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
