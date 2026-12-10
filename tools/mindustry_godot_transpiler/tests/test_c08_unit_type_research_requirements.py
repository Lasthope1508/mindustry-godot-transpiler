import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
UNIT_TYPE_STATE = ROOT / 'godot-mindustry/src/game/SourceUnitTypeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitTypeResearchRequirementsProof.gd'

PROOF_KEYS = [
    'research_requirements_returns_cached_when_present',
    'research_requirements_computes_and_rounds',
    'research_requirements_filters_zero_amounts',
    'research_requirements_falls_back_to_super_when_stacks_null',
    'research_requirements_branch_cached',
    'research_requirements_branch_computed',
    'research_requirements_branch_fallback',
    'research_requirements_envelope_keys_exact',
]

EXPECTED_EXPRS = [
    '    public ItemStack[] researchRequirements(){',
    '        if(cachedRequirements != null){',
    '            return cachedRequirements;',
    '        ItemStack[] stacks = getRequirements(null, null);',
    '        if(stacks != null){',
    '                out[i] = new ItemStack(stacks[i].item, UI.roundAmount((int)(stacks[i].amount * researchCostMultiplier)));',
    '            out = Structs.filter(ItemStack.class, out, stack -> stack.amount > 0);',
    '            cachedRequirements = out;',
    '            return out;',
    '        return super.researchRequirements();',
    'public class UnitType extends UnlockableContent implements Senseable{',
]


class C08UnitTypeResearchRequirementsTests(unittest.TestCase):
    def test_c08_unit_type_research_requirements_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # UnitType.researchRequirements() (UnitType.java:1408-1430) is
        # the fifth of the five bundled methods of N2661
        # (batch C8-37 SLOT-B10, Tier B). Frame: the
        # GD function receives precomputed values --
        # the stacks, the multiplier and the
        # precomputed super result -- no live
        # object or unported method is called
        # from GD.
        self.assertIn(
            'UnitType.researchRequirements()',
            ledger['N2661']['java_method'],
        )
        for symbol_name in [
                'source_unit_type_research_requirements_state_input.cached_requirements',
                'source_unit_type_research_requirements_state_input.stacks',
                'source_unit_type_research_requirements_state_input.research_cost_multiplier',
                'source_unit_type_research_requirements_state_input.super_requirements',
                'source_unit_type_research_requirements_state_result.requirements',
                'source_unit_type_research_requirements_state_result.cached_requirements',
                'source_unit_type_research_requirements_state_result.branch',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2661']['source_symbols'],
                )
        self.assertIn(
            'SourceUnitTypeState.source_unit_type_research_requirements_state',
            ledger['N2661']['godot_owner'],
        )
        self.assertIn(
            '/root/C08UnitTypeResearchRequirementsProof',
            ledger['N2661']['runtime_proof'],
        )
        for name in [
                'test_c08_unit_type_research_requirements_registration',
                'test_all_c08_unit_type_research_requirements_input_evidence_is_exact',
                'test_unit_type_research_requirements_state',
                'test_reference_graph_and_actual_c08_unit_type_research_requirements',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2661']['tests'])
        for symbol_name in [
                'source_unit_type_research_requirements_state_input.cached_requirements',
                'source_unit_type_research_requirements_state_input.stacks',
                'source_unit_type_research_requirements_state_input.research_cost_multiplier',
                'source_unit_type_research_requirements_state_input.super_requirements',
                'source_unit_type_research_requirements_state_result.requirements',
                'source_unit_type_research_requirements_state_result.cached_requirements',
                'source_unit_type_research_requirements_state_result.branch',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_research_requirements_state'))
        self.assertTrue(ledger['N2661']['deferred_exprs'])

    def test_all_c08_unit_type_research_requirements_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_unit_type_research_requirements_state_input.cached_requirements',
                'source_unit_type_research_requirements_state_input.stacks',
                'source_unit_type_research_requirements_state_input.research_cost_multiplier',
                'source_unit_type_research_requirements_state_input.super_requirements',
                'source_unit_type_research_requirements_state_result.requirements',
                'source_unit_type_research_requirements_state_result.cached_requirements',
                'source_unit_type_research_requirements_state_result.branch',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_research_requirements_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/UnitType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2661']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_type_research_requirements_state(self):
        gd_state = UNIT_TYPE_STATE.read_text(encoding='utf-8')
        # UnitType.researchRequirements() (UnitType.java:1408-1430):
        # the GD function follows the frame of the
        # C8-30 SLOT-B10 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_unit_type_research_requirements_state(cached_requirements: Variant, stacks: Variant, research_cost_multiplier: float, super_requirements: Variant) -> Dictionary:', gd_state)
        self.assertIn('return {"requirements": cached_requirements, "cached_requirements": cached_requirements, "branch": "cached"}', gd_state)
        self.assertIn('return {"requirements": super_requirements, "cached_requirements": null, "branch": "fallback"}', gd_state)
        self.assertLess(gd_state.index('static func source_unit_type_get_first_requirements_state('), gd_state.index('static func source_unit_type_research_requirements_state('))
        self.assertLess(gd_state.index('static func source_unit_type_research_requirements_state('), gd_state.index('static func generated_create_controller_bridge_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_type_research_requirements(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitTypeResearchRequirementsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_TYPE_RESEARCH_REQUIREMENTS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
