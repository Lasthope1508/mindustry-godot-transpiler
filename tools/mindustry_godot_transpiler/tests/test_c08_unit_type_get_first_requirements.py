import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
UNIT_TYPE_STATE = ROOT / 'godot-mindustry/src/game/SourceUnitTypeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitTypeGetFirstRequirementsProof.gd'

PROOF_KEYS = [
    'get_first_requirements_returns_memo_when_present',
    'get_first_requirements_computes_when_memo_null',
    'get_first_requirements_returns_null_when_computed_null',
    'get_first_requirements_memo_unchanged',
    'get_first_requirements_envelope_keys_exact',
    'get_first_requirements_deterministic',
    'get_first_requirements_stateless_across_calls',
    'get_first_requirements_empty_array',
]

EXPECTED_EXPRS = [
    '    public @Nullable ItemStack[] getFirstRequirements(){',
    '        if(firstRequirements == null){',
    '            firstRequirements = getRequirements(null, null);',
    '        return firstRequirements;',
    'public class UnitType extends UnlockableContent implements Senseable{',
]


class C08UnitTypeGetFirstRequirementsTests(unittest.TestCase):
    def test_c08_unit_type_get_first_requirements_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # UnitType.getFirstRequirements() (UnitType.java:1400-1405) is
        # the fourth of the five bundled methods of N2661
        # (batch C8-37 SLOT-B10, Tier B). Frame: the
        # GD function receives the precomputed memo
        # plus the precomputed getRequirements
        # result -- getRequirements itself lives in
        # SLOT-C1, not here.
        self.assertIn(
            'UnitType.getFirstRequirements()',
            ledger['N2661']['java_method'],
        )
        for symbol_name in [
                'source_unit_type_get_first_requirements_state_input.first_requirements',
                'source_unit_type_get_first_requirements_state_input.requirements',
                'source_unit_type_get_first_requirements_state_result.requirements',
                'source_unit_type_get_first_requirements_state_result.first_requirements',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2661']['source_symbols'],
                )
        self.assertIn(
            'SourceUnitTypeState.source_unit_type_get_first_requirements_state',
            ledger['N2661']['godot_owner'],
        )
        self.assertIn(
            '/root/C08UnitTypeGetFirstRequirementsProof',
            ledger['N2661']['runtime_proof'],
        )
        for name in [
                'test_c08_unit_type_get_first_requirements_registration',
                'test_all_c08_unit_type_get_first_requirements_input_evidence_is_exact',
                'test_unit_type_get_first_requirements_state',
                'test_reference_graph_and_actual_c08_unit_type_get_first_requirements',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2661']['tests'])
        for symbol_name in [
                'source_unit_type_get_first_requirements_state_input.first_requirements',
                'source_unit_type_get_first_requirements_state_input.requirements',
                'source_unit_type_get_first_requirements_state_result.requirements',
                'source_unit_type_get_first_requirements_state_result.first_requirements',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_get_first_requirements_state'))
        self.assertTrue(ledger['N2661']['deferred_exprs'])

    def test_all_c08_unit_type_get_first_requirements_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_unit_type_get_first_requirements_state_input.first_requirements',
                'source_unit_type_get_first_requirements_state_input.requirements',
                'source_unit_type_get_first_requirements_state_result.requirements',
                'source_unit_type_get_first_requirements_state_result.first_requirements',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_get_first_requirements_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/UnitType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2661']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_type_get_first_requirements_state(self):
        gd_state = UNIT_TYPE_STATE.read_text(encoding='utf-8')
        # UnitType.getFirstRequirements() (UnitType.java:1400-1405):
        # the GD function follows the frame of the
        # C8-30 SLOT-B10 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_unit_type_get_first_requirements_state(first_requirements: Variant, requirements: Variant) -> Dictionary:', gd_state)
        self.assertIn('return {"requirements": first_requirements, "first_requirements": first_requirements}', gd_state)
        self.assertIn('return {"requirements": requirements, "first_requirements": requirements}', gd_state)
        self.assertLess(gd_state.index('static func source_unit_type_get_build_time_state('), gd_state.index('static func source_unit_type_get_first_requirements_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_type_get_first_requirements(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitTypeGetFirstRequirementsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_TYPE_GET_FIRST_REQUIREMENTS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
