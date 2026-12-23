import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceAdministrationState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AdministrationConfigDebugProof.gd'

PROOF_KEYS = ['debug_true', 'debug_false', 'value_passthrough', 'idempotent', 'result_shape', 'bool_type', 'repeat_stable', 'no_ops']

EXPECTED_EXPRS = []

INPUT_SYMBOLS = ['source_administration_config_debug_state_input.debug_value', 'source_administration_config_debug_state_result.debug']


class C08AdministrationConfigDebugTests(unittest.TestCase):
    def test_c08_administration_config_debug_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Administration.Config.debug()', ledger['N2887']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2887']['source_symbols'])
        self.assertIn('SourceAdministrationState.source_administration_config_debug_state', ledger['N2887']['godot_owner'])
        self.assertIn('/root/C08AdministrationConfigDebugProof', ledger['N2887']['runtime_proof'])
        for name in ['test_c08_administration_config_debug_registration', 'test_all_c08_administration_config_debug_input_evidence_is_exact', 'test_administration_config_debug_state', 'test_reference_graph_and_actual_c08_administration_config_debug']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2887']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceAdministrationState.source_administration_config_debug_state'))
        self.assertTrue(ledger['N2887']['deferred_exprs'])
        self.assertTrue(any('N2630' in d for d in ledger['N2887']['deferred_exprs']))

    def test_all_c08_administration_config_debug_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_config_debug_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Administration.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2887']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_administration_config_debug_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_administration_config_debug_state(', state)
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_administration_config_debug(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AdministrationConfigDebugProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ADMINISTRATION_CONFIG_DEBUG_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
