import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ADMINISTRATION_STATE = ROOT / 'godot-mindustry/src/game/SourceAdministrationState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AdministrationConfigGetProof.gd'

PROOF_KEYS = [
    'get_returns_stored_when_present',
    'get_returns_default_when_absent',
    'get_returns_string_default_when_absent',
    'get_returns_one_key_envelope',
    'get_result_has_value_key',
    'get_deterministic',
    'get_stateless_across_calls',
    'get_output_is_int',
]

EXPECTED_EXPRS = [
    '        public Object get(){',
    '            return Core.settings.get(key, defaultValue);',
    '    public static class Config{',
]


class C08AdministrationConfigGetTests(unittest.TestCase):
    def test_c08_administration_config_get_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Administration.Config.get() (Administration.java:586-588) is one of
        # the ten bundled methods of N2617
        # (batch C8-28 SLOT-A2, Tier A). Frame: the
        # GD function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'Administration.Config.get()',
            ledger['N2617']['java_method'],
        )
        for symbol_name in [
                'source_administration_config_get_state_input.stored_present',
                'source_administration_config_get_state_input.stored_value',
                'source_administration_config_get_state_input.default_value',
                'source_administration_config_get_state_result.value',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2617']['source_symbols'],
                )
        self.assertIn(
            'SourceAdministrationState.source_administration_config_get_state',
            ledger['N2617']['godot_owner'],
        )
        self.assertIn(
            '/root/C08AdministrationConfigGetProof',
            ledger['N2617']['runtime_proof'],
        )
        for name in [
                'test_c08_administration_config_get_registration',
                'test_all_c08_administration_config_get_input_evidence_is_exact',
                'test_administration_config_get_state',
                'test_reference_graph_and_actual_c08_administration_config_get',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2617']['tests'])
        for symbol_name in [
                'source_administration_config_get_state_input.stored_present',
                'source_administration_config_get_state_input.stored_value',
                'source_administration_config_get_state_input.default_value',
                'source_administration_config_get_state_result.value',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_config_get_state'))
        self.assertTrue(ledger['N2617']['deferred_exprs'])

    def test_all_c08_administration_config_get_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_administration_config_get_state_input.stored_present',
                'source_administration_config_get_state_input.stored_value',
                'source_administration_config_get_state_input.default_value',
                'source_administration_config_get_state_result.value',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_config_get_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Administration.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2617']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_administration_config_get_state(self):
        gd_state = ADMINISTRATION_STATE.read_text(encoding='utf-8')
        # Administration.Config.get() (Administration.java:586-588):
        # the GD function follows the frame of the
        # C8-26 SLOT-A7 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_administration_config_get_state(stored_present: bool, stored_value: Variant, default_value: Variant) -> Dictionary:', gd_state)
        self.assertIn('return {"value": stored_value if stored_present else default_value}', gd_state)
        self.assertLess(gd_state.index('static func source_administration_config_is_string_state('), gd_state.index('static func source_administration_config_get_state('))
        self.assertLess(gd_state.index('static func source_administration_config_get_state('), gd_state.index('static func source_administration_config_bool_state('))

        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_administration_config_get(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AdministrationConfigGetProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ADMINISTRATION_CONFIG_GET_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
