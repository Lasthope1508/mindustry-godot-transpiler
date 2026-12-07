"""Strict source/ABI linkage for explicit completion and source overload binding."""
import copy
from pathlib import Path
import unittest
from mindustry_port.generated_bindings import validate_generated_bindings
from register_c08_l_executor_set_i_run import records, KEY

PROJECT = Path(__file__).resolve().parents[3] / 'godot-mindustry'

class GeneratedCompletionBindingTests(unittest.TestCase):
    def binding(self):
        symbols, _, _ = records()
        return {'symbols': {KEY: symbols[KEY]}}

    def test_explicit_source_void_completion_and_overloads_are_linked(self):
        report = validate_generated_bindings(PROJECT, self.binding())
        self.assertEqual(report['errors'], [])
        self.assertEqual(report['validated_methods'], 1)

    def test_transport_cannot_change_void_semantics_or_source_signature(self):
        for field, value in [('normal', 'NORMAL_VALUE'), ('abrupt', 'NORMAL_VOID'),
                             ('resource', 'res://src/runtime/Other.gd')]:
            registry = self.binding()
            registry['symbols'][KEY]['generated_binding']['completion_transport'][field] = value
            with self.subTest(field=field):
                self.assertTrue(validate_generated_bindings(PROJECT, registry)['errors'])
        registry = self.binding()
        registry['symbols'][KEY]['generated_binding']['source_params'][0]['name'] = 'other'
        self.assertTrue(validate_generated_bindings(PROJECT, registry)['errors'])

    def test_each_constructor_declaration_and_visibility_must_match(self):
        for mutation in ['drop', 'visibility', 'arg']:
            registry = self.binding()
            overloads = registry['symbols'][KEY]['generated_binding']['constructor']['source_overloads']
            if mutation == 'drop': overloads.pop()
            elif mutation == 'visibility': overloads[1]['modifiers'] = ['public']
            else: overloads[0]['parameters'][0]['type'] = 'Object'
            with self.subTest(mutation=mutation):
                self.assertTrue(validate_generated_bindings(PROJECT, registry)['errors'])

    def test_reference_field_mapping_cannot_change_source_type_or_storage(self):
        for mapping in [{'Object': 'Object'}, {'LVar': 'Variant'}, {'LVar': 'Object', 'int': 'Object'}]:
            registry = self.binding()
            registry['symbols'][KEY]['generated_binding']['reference_field_types'] = copy.deepcopy(mapping)
            with self.subTest(mapping=mapping):
                self.assertTrue(validate_generated_bindings(PROJECT, registry)['errors'])

if __name__ == '__main__':
    unittest.main()
