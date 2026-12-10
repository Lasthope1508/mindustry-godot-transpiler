import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
UNIT_TYPE_STATE = ROOT / 'godot-mindustry/src/game/SourceUnitTypeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitTypeGetRequirementsProof.gd'

PROOF_KEYS = [
    'get_requirements_reconstructor_branch',
    'get_requirements_factory_branch',
    'get_requirements_assembler_expands_blocks',
    'get_requirements_assembler_expands_units',
    'get_requirements_none_returns_null',
    'get_requirements_envelope_keys_exact',
    'get_requirements_deterministic',
    'get_requirements_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public @Nullable ItemStack[] getRequirements(@Nullable UnitType[] prevReturn, @Nullable float[] timeReturn){',
    '        var rec = (Reconstructor)content.blocks().find(b -> b instanceof Reconstructor re && re.upgrades.contains(u -> u[1] == this));',
    '        if(rec != null && rec.findConsumer(i -> i instanceof ConsumeItems) instanceof ConsumeItems ci){',
    '                prevReturn[0] = rec.upgrades.find(u -> u[1] == this)[0];',
    '                timeReturn[0] = rec.constructTime;',
    '            return ci.items;',
    '            var factory = (UnitFactory)content.blocks().find(u -> u instanceof UnitFactory uf && uf.plans.contains(p -> p.unit == this));',
    '                    timeReturn[0] = plan.time;',
    '                return plan.requirements;',
    '                var assembler = (UnitAssembler)content.blocks().find(u -> u instanceof UnitAssembler a && a.plans.contains(p -> p.unit == this));',
    '                    ItemSeq reqs = new ItemSeq();',
    '                        if(bstack.item instanceof Block block){',
    '                                reqs.add(stack.item, stack.amount * bstack.amount);',
    '                        }else if(bstack.item instanceof UnitType unit){',
    '                    return reqs.toArray();',
    '        return null;',
    'public class UnitType extends UnlockableContent implements Senseable{',
]


class C08UnitTypeGetRequirementsTests(unittest.TestCase):
    def test_c08_unit_type_get_requirements_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # UnitType.getRequirements(UnitType[], float[])
        # (UnitType.java:1350-1398) is the second of
        # the two bundled methods of N2662 (batch
        # C8-37 SLOT-C1, Tier C). Frame: the GD
        # function receives the precomputed block
        # lookup (which kind matched + its data);
        # the content.blocks() search itself is NOT
        # ported here.
        self.assertIn(
            'UnitType.getRequirements(UnitType[], float[])',
            ledger['N2662']['java_method'],
        )
        for symbol_name in [
                'source_unit_type_get_requirements_state_input.lookup_kind',
                'source_unit_type_get_requirements_state_input.prev_unit',
                'source_unit_type_get_requirements_state_input.construct_time',
                'source_unit_type_get_requirements_state_input.consumer_items',
                'source_unit_type_get_requirements_state_input.plan_time',
                'source_unit_type_get_requirements_state_input.plan_requirements',
                'source_unit_type_get_requirements_state_result.requirements',
                'source_unit_type_get_requirements_state_result.prev_unit',
                'source_unit_type_get_requirements_state_result.time',
                'source_unit_type_get_requirements_state_result.branch',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2662']['source_symbols'],
                )
        self.assertIn(
            'SourceUnitTypeState.source_unit_type_get_requirements_state',
            ledger['N2662']['godot_owner'],
        )
        self.assertIn(
            '/root/C08UnitTypeGetRequirementsProof',
            ledger['N2662']['runtime_proof'],
        )
        for name in [
                'test_c08_unit_type_get_requirements_registration',
                'test_all_c08_unit_type_get_requirements_input_evidence_is_exact',
                'test_unit_type_get_requirements_state',
                'test_reference_graph_and_actual_c08_unit_type_get_requirements',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2662']['tests'])
        for symbol_name in [
                'source_unit_type_get_requirements_state_input.lookup_kind',
                'source_unit_type_get_requirements_state_result.requirements',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_get_requirements_state'))
        self.assertTrue(ledger['N2662']['deferred_exprs'])

    def test_all_c08_unit_type_get_requirements_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_unit_type_get_requirements_state_input.lookup_kind',
                'source_unit_type_get_requirements_state_input.prev_unit',
                'source_unit_type_get_requirements_state_input.construct_time',
                'source_unit_type_get_requirements_state_input.consumer_items',
                'source_unit_type_get_requirements_state_input.plan_time',
                'source_unit_type_get_requirements_state_input.plan_requirements',
                'source_unit_type_get_requirements_state_result.requirements',
                'source_unit_type_get_requirements_state_result.prev_unit',
                'source_unit_type_get_requirements_state_result.time',
                'source_unit_type_get_requirements_state_result.branch',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_get_requirements_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/UnitType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2662']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_type_get_requirements_state(self):
        gd_state = UNIT_TYPE_STATE.read_text(encoding='utf-8')
        # UnitType.getRequirements(UnitType[], float[])
        # (UnitType.java:1350-1398): the GD function
        # follows the frame of the C8-30 SLOT-C1
        # draft: precomputed values in, result
        # envelope out. Function order in the GD
        # file follows the Java order.
        self.assertIn('static func source_unit_type_get_requirements_state(lookup_kind: String, prev_unit: Variant, construct_time: float, consumer_items: Variant, plan_time: float, plan_requirements: Array) -> Dictionary:', gd_state)
        self.assertIn('"branch": "reconstructor"', gd_state)
        self.assertIn('"branch": "assembler"', gd_state)
        self.assertLess(gd_state.index('static func source_unit_type_get_total_requirements_state('), gd_state.index('static func source_unit_type_get_requirements_state('))
        self.assertLess(gd_state.index('static func source_unit_type_get_requirements_state('), gd_state.index('static func source_unit_type_get_first_requirements_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_type_get_requirements(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitTypeGetRequirementsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_TYPE_GET_REQUIREMENTS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
