import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUnitTypeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitTypeIsBannedProof.gd'

PROOF_KEYS = ['banned_true', 'banned_false', 'bool_not_int', 'ops_carries_self', 'ops_single', 'repeat_call_same', 'null_self_still_delegates', 'input_unchanged']

EXPECTED_EXPRS = []

INPUT_SYMBOLS = ['source_unit_type_is_banned_state_input.banned', 'source_unit_type_is_banned_state_input.self_unit', 'source_unit_type_is_banned_state_result.is_banned', 'source_unit_type_is_banned_state_result.ops']


class C08UnitTypeIsBannedTests(unittest.TestCase):
    def test_c08_unit_type_is_banned_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UnitType.isBanned()', ledger['N2884']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2884']['source_symbols'])
        self.assertIn('SourceUnitTypeState.source_unit_type_is_banned_state', ledger['N2884']['godot_owner'])
        self.assertIn('/root/C08UnitTypeIsBannedProof', ledger['N2884']['runtime_proof'])
        for name in ['test_c08_unit_type_is_banned_registration', 'test_all_c08_unit_type_is_banned_input_evidence_is_exact', 'test_unit_type_is_banned_state', 'test_reference_graph_and_actual_c08_unit_type_is_banned']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2884']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_is_banned_state'))
        self.assertTrue(any('twin-register' in d and 'N1630' in d for d in ledger['N2884']['deferred_exprs']))

    def test_all_c08_unit_type_is_banned_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_is_banned_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/UnitType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2884']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_type_is_banned_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_unit_type_is_banned_state(', state)
        self.assertLess(state.index('static func source_unit_type_supports_env_state('), state.index('static func source_unit_type_is_banned_state('))
        self.assertLess(state.index('static func source_unit_type_is_banned_state('), state.index('static func source_unit_type_get_dependencies_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_type_is_banned(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitTypeIsBannedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_TYPE_IS_BANNED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
