"""Zero-credit ABI registration preserves the original source-method owners."""
import json
from pathlib import Path
import unittest

from mindustry_port.generated_bindings import validate_generated_bindings

ROOT = Path(__file__).resolve().parents[3]
PROJECT = ROOT / 'godot-mindustry'
KEYS = ['java_infrastructure_failure.generated_transport',
        'lvar_value_dispatch.generated_compatibility',
        'source_l_var_obj.generated_completion_bridge',
        'source_l_var_num.generated_completion_bridge']


class LVarValueRegistrationTests(unittest.TestCase):
    def registry(self):
        return json.loads((PROJECT / 'src/generated/source_symbol_registry.json').read_text(encoding='utf8'))

    def test_registered_zero_credit_and_legacy_owners_retained(self):
        symbols = self.registry()['symbols']
        for key in KEYS:
            with self.subTest(key=key):
                self.assertTrue(key in symbols, 'value ABI registration missing: ' + key)
                self.assertEqual(symbols[key]['source_method_credit'], 0)
        for name, index in [('obj', 1), ('num', 4)]:
            original = symbols['source_l_var_' + name + '.generated_receiver']
            self.assertEqual(original['source_slice'], 'N3014')
            self.assertEqual(original['godot_owner'], f'LVar.java_method_{name}_{index}')

    def test_real_registry_positive_value_bindings_validate(self):
        symbols = self.registry()['symbols']
        selected = {}
        for key in KEYS[2:]:
            self.assertTrue(key in symbols, 'positive value binding missing: ' + key)
            selected[key] = symbols[key]
        self.assertEqual(validate_generated_bindings(PROJECT, {'symbols': selected}),
                         {'errors': [], 'validated_methods': 2})

    def test_refusal_api_state_and_pending_object_domain_are_explicit(self):
        symbols = self.registry()['symbols']
        self.assertTrue(KEYS[0] in symbols)
        refusal = symbols[KEYS[0]]
        self.assertEqual(set(refusal['generated_adapter_state']), {'_reason', '_source_descriptor'})
        self.assertTrue(KEYS[1] in symbols)
        dispatch = symbols[KEYS[1]]
        self.assertEqual(dispatch['production_enrolled_resources'],
                         ['res://src/generated/classes/mindustry/logic/LVar.gd'])
        self.assertTrue(dispatch['pending_domains'])
        self.assertIn('ConditionOp', dispatch['acceptance_scope'])


if __name__ == '__main__':
    unittest.main()
