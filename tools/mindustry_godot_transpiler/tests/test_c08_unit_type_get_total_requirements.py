import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
UNIT_TYPE_STATE = ROOT / 'godot-mindustry/src/game/SourceUnitTypeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitTypeGetTotalRequirementsProof.gd'

PROOF_KEYS = [
    'get_total_requirements_cached_memo',
    'get_total_requirements_empty_when_no_result',
    'get_total_requirements_accumulates_build_time',
    'get_total_requirements_merges_prev_unit',
    'get_total_requirements_envelope_keys_exact',
    'get_total_requirements_deterministic',
    'get_total_requirements_stateless_across_calls',
    'get_total_requirements_build_time_is_float',
]

EXPECTED_EXPRS = [
    '    public ItemStack[] getTotalRequirements(){',
    '        if(totalRequirements == null){',
    '            ItemStack[] result = getRequirements(ret, timeret);',
    '            totalRequirements = ItemStack.empty;',
    '                total.add(result);',
    '                    total.add(ret[0].getTotalRequirements());',
    '                totalRequirements = total.toArray();',
    '                buildTime += stack.item.cost * stack.amount;',
    '        return totalRequirements;',
    'public class UnitType extends UnlockableContent implements Senseable{',
]


class C08UnitTypeGetTotalRequirementsTests(unittest.TestCase):
    def test_c08_unit_type_get_total_requirements_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # UnitType.getTotalRequirements() (UnitType.java:1323-1347) is
        # the first of the two bundled methods of N2662
        # (batch C8-37 SLOT-C1, Tier C). Frame: the
        # GD function receives the precomputed
        # getRequirements result + the precomputed
        # prev-unit total requirements + item costs;
        # GD does the ItemSeq accumulation and the
        # buildTime sum itself.
        self.assertIn(
            'UnitType.getTotalRequirements()',
            ledger['N2662']['java_method'],
        )
        for symbol_name in [
                'source_unit_type_get_total_requirements_state_input.total_requirements',
                'source_unit_type_get_total_requirements_state_input.build_time',
                'source_unit_type_get_total_requirements_state_input.requirements_result',
                'source_unit_type_get_total_requirements_state_input.prev_unit',
                'source_unit_type_get_total_requirements_state_input.prev_total_requirements',
                'source_unit_type_get_total_requirements_state_input.item_costs',
                'source_unit_type_get_total_requirements_state_result.requirements',
                'source_unit_type_get_total_requirements_state_result.total_requirements',
                'source_unit_type_get_total_requirements_state_result.build_time',
                'source_unit_type_get_total_requirements_state_result.branch',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2662']['source_symbols'],
                )
        self.assertIn(
            'SourceUnitTypeState.source_unit_type_get_total_requirements_state',
            ledger['N2662']['godot_owner'],
        )
        self.assertIn(
            '/root/C08UnitTypeGetTotalRequirementsProof',
            ledger['N2662']['runtime_proof'],
        )
        for name in [
                'test_c08_unit_type_get_total_requirements_registration',
                'test_all_c08_unit_type_get_total_requirements_input_evidence_is_exact',
                'test_unit_type_get_total_requirements_state',
                'test_reference_graph_and_actual_c08_unit_type_get_total_requirements',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2662']['tests'])
        for symbol_name in [
                'source_unit_type_get_total_requirements_state_input.total_requirements',
                'source_unit_type_get_total_requirements_state_result.requirements',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_get_total_requirements_state'))
        self.assertTrue(ledger['N2662']['deferred_exprs'])

    def test_all_c08_unit_type_get_total_requirements_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_unit_type_get_total_requirements_state_input.total_requirements',
                'source_unit_type_get_total_requirements_state_input.build_time',
                'source_unit_type_get_total_requirements_state_input.requirements_result',
                'source_unit_type_get_total_requirements_state_input.prev_unit',
                'source_unit_type_get_total_requirements_state_input.prev_total_requirements',
                'source_unit_type_get_total_requirements_state_input.item_costs',
                'source_unit_type_get_total_requirements_state_result.requirements',
                'source_unit_type_get_total_requirements_state_result.total_requirements',
                'source_unit_type_get_total_requirements_state_result.build_time',
                'source_unit_type_get_total_requirements_state_result.branch',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_get_total_requirements_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/UnitType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2662']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_type_get_total_requirements_state(self):
        gd_state = UNIT_TYPE_STATE.read_text(encoding='utf-8')
        # UnitType.getTotalRequirements() (UnitType.java:1323-1347):
        # the GD function follows the frame of the
        # C8-30 SLOT-C1 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_unit_type_get_total_requirements_state(total_requirements: Variant, build_time: float, requirements_result: Variant, prev_unit: Variant, prev_total_requirements: Variant, item_costs: Dictionary) -> Dictionary:', gd_state)
        self.assertIn('"branch": "cached"', gd_state)
        self.assertIn('"branch": "computed"', gd_state)
        self.assertLess(gd_state.index('static func source_unit_type_get_build_time_state('), gd_state.index('static func source_unit_type_get_total_requirements_state('))
        self.assertLess(gd_state.index('static func source_unit_type_get_total_requirements_state('), gd_state.index('static func source_unit_type_get_first_requirements_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_type_get_total_requirements(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitTypeGetTotalRequirementsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_TYPE_GET_TOTAL_REQUIREMENTS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
