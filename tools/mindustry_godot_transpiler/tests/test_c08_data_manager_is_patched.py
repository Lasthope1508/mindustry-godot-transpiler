import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA_MANAGER_STATE = ROOT / 'godot-mindustry/src/game/SourceDataManagerState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataManagerIsPatchedProof.gd'

PROOF_KEYS = [
    'is_patched_true_for_patched',
    'is_patched_false_for_unpatched',
    'is_patched_is_bool',
    'is_patched_returns_one_key_envelope',
    'is_patched_result_has_is_patched_key',
    'is_patched_deterministic',
    'is_patched_stateless_across_calls',
    'is_patched_distinguishes_values',
]

EXPECTED_EXPRS = [
    '    public boolean isPatched(Object content){',
    '        return patcher.isPatched(content);',
    'public class DataManager{',
]


class C08DataManagerIsPatchedTests(unittest.TestCase):
    def test_c08_data_manager_is_patched_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # DataManager.isPatched(Object) (DataManager.java:273-275) is one of
        # the eleven bundled methods of N2619
        # (batch C8-28 SLOT-A4, Tier A). Frame: the
        # GD function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'DataManager.isPatched(Object)',
            ledger['N2619']['java_method'],
        )
        for symbol_name in [
                'source_data_manager_is_patched_state_input.patched',
                'source_data_manager_is_patched_state_result.is_patched',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2619']['source_symbols'],
                )
        self.assertIn(
            'SourceDataManagerState.source_data_manager_is_patched_state',
            ledger['N2619']['godot_owner'],
        )
        self.assertIn(
            '/root/C08DataManagerIsPatchedProof',
            ledger['N2619']['runtime_proof'],
        )
        for name in [
                'test_c08_data_manager_is_patched_registration',
                'test_all_c08_data_manager_is_patched_input_evidence_is_exact',
                'test_data_manager_is_patched_state',
                'test_reference_graph_and_actual_c08_data_manager_is_patched',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2619']['tests'])
        for symbol_name in [
                'source_data_manager_is_patched_state_input.patched',
                'source_data_manager_is_patched_state_result.is_patched',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataManagerState.source_data_manager_is_patched_state'))
        self.assertTrue(ledger['N2619']['deferred_exprs'])

    def test_all_c08_data_manager_is_patched_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_data_manager_is_patched_state_input.patched',
                'source_data_manager_is_patched_state_result.is_patched',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataManagerState.source_data_manager_is_patched_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataManager.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2619']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_manager_is_patched_state(self):
        gd_state = DATA_MANAGER_STATE.read_text(encoding='utf-8')
        # DataManager.isPatched(Object) (DataManager.java:273-275):
        # the GD function follows the frame of the
        # C8-26 SLOT-A9 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_data_manager_is_patched_state(patched: bool) -> Dictionary:', gd_state)
        self.assertIn('return {"is_patched": patched}', gd_state)
        self.assertLess(gd_state.index('static func source_data_manager_is_patched_state'), gd_state.index('static func source_data_manager_get_assets_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_manager_is_patched(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataManagerIsPatchedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_MANAGER_IS_PATCHED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
