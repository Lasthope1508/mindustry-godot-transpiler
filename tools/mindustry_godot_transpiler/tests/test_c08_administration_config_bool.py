import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ADMINISTRATION_STATE = ROOT / 'godot-mindustry/src/game/SourceAdministrationState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AdministrationConfigBoolProof.gd'

PROOF_KEYS = [
    'bool_returns_stored_true',
    'bool_returns_default_when_absent',
    'bool_returns_stored_false',
    'bool_returns_one_key_envelope',
    'bool_result_has_bool_value_key',
    'bool_deterministic',
    'bool_stateless_across_calls',
    'bool_output_is_bool',
]

EXPECTED_EXPRS = [
    '        public boolean bool(){',
    '            return Core.settings.getBool(key, (Boolean)defaultValue);',
    '    public static class Config{',
]


class C08AdministrationConfigBoolTests(unittest.TestCase):
    def test_c08_administration_config_bool_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Administration.Config.bool() (Administration.java:590-592) is one of
        # the ten bundled methods of N2617
        # (batch C8-28 SLOT-A2, Tier A). Frame: the
        # GD function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'Administration.Config.bool()',
            ledger['N2617']['java_method'],
        )
        for symbol_name in [
                'source_administration_config_bool_state_input.stored_present',
                'source_administration_config_bool_state_input.stored_value',
                'source_administration_config_bool_state_input.default_value',
                'source_administration_config_bool_state_result.bool_value',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2617']['source_symbols'],
                )
        self.assertIn(
            'SourceAdministrationState.source_administration_config_bool_state',
            ledger['N2617']['godot_owner'],
        )
        self.assertIn(
            '/root/C08AdministrationConfigBoolProof',
            ledger['N2617']['runtime_proof'],
        )
        for name in [
                'test_c08_administration_config_bool_registration',
                'test_all_c08_administration_config_bool_input_evidence_is_exact',
                'test_administration_config_bool_state',
                'test_reference_graph_and_actual_c08_administration_config_bool',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2617']['tests'])
        for symbol_name in [
                'source_administration_config_bool_state_input.stored_present',
                'source_administration_config_bool_state_input.stored_value',
                'source_administration_config_bool_state_input.default_value',
                'source_administration_config_bool_state_result.bool_value',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_config_bool_state'))
        self.assertTrue(ledger['N2617']['deferred_exprs'])

    def test_all_c08_administration_config_bool_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_administration_config_bool_state_input.stored_present',
                'source_administration_config_bool_state_input.stored_value',
                'source_administration_config_bool_state_input.default_value',
                'source_administration_config_bool_state_result.bool_value',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_config_bool_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Administration.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2617']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_administration_config_bool_state(self):
        gd_state = ADMINISTRATION_STATE.read_text(encoding='utf-8')
        # Administration.Config.bool() (Administration.java:590-592):
        # the GD function follows the frame of the
        # C8-26 SLOT-A7 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_administration_config_bool_state(stored_present: bool, stored_value: bool, default_value: bool) -> Dictionary:', gd_state)
        self.assertIn('return {"bool_value": stored_value if stored_present else default_value}', gd_state)
        self.assertLess(gd_state.index('static func source_administration_config_get_state('), gd_state.index('static func source_administration_config_bool_state('))
        self.assertLess(gd_state.index('static func source_administration_config_bool_state('), gd_state.index('static func source_administration_config_num_state('))

        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_administration_config_bool(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AdministrationConfigBoolProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ADMINISTRATION_CONFIG_BOOL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
