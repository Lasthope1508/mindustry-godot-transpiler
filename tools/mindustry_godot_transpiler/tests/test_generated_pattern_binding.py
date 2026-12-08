"""Positive actual top-level class ABI without weakening nested/interface checks."""
import json
from pathlib import Path
import unittest
from mindustry_port.generated_bindings import validate_generated_bindings
from mindustry_port.java_signatures import selected_virtual_signature

PROJECT = Path(__file__).resolve().parents[3] / 'godot-mindustry'
RESOURCE = 'res://src/generated/classes/mindustry/entities/pattern/ShootPattern.gd'


def binding_record(index):
    text = (PROJECT / RESOURCE.removeprefix('res://')).read_text(encoding='utf8')
    methods = json.loads(next(line.split(' := ', 1)[1] for line in text.splitlines()
                             if line.startswith('const JAVA_METHODS := ')))
    qualified = 'mindustry.entities.pattern.ShootPattern'
    signature = selected_virtual_signature(qualified, methods[index])
    owner = 'ShootPattern.' + signature['method']
    return dict(godot_owner=owner, generated_owner=owner, generated_binding=dict(
        resource=RESOURCE, java_qualified_name=qualified, java_enclosing_type='',
        dispatch_kind='java_signature_virtual', method=signature['method'], resolved_signature=signature,
        source_method='shoot', source_index=index, source_params=methods[index]['parameters'],
        source_modifiers=['public'], source_return_type='void', return_type='Variant', static=False,
        fields={'shots': 'int', 'firstShotDelay': 'float', 'shotDelay': 'float'},
        completion_transport=dict(resource='res://src/runtime/JavaCompletion.gd', normal='NORMAL_VOID', abrupt='THROW'),
        implicit_noarg_constructor=True))


class GeneratedPatternBindingTests(unittest.TestCase):
    def test_both_actual_class_overloads_link_to_source(self):
        registry = {'symbols': {str(i): binding_record(i) for i in range(2)}}
        self.assertEqual(validate_generated_bindings(PROJECT, registry), {'errors': [], 'validated_methods': 2})

    def test_register_uses_exact_actual_binding_not_legacy_projection(self):
        from register_c08_shoot_pattern_actual import records
        symbols, _, ledger = records()
        for index, suffix in enumerate(['shoot3', 'shoot2']):
            self.assertEqual(symbols['source_shoot_pattern_actual.' + suffix]['generated_binding'],
                             binding_record(index)['generated_binding'])
        self.assertEqual(ledger['source_method_credit'], 0)
        self.assertEqual(ledger['planned_source_method_credit'], 1)
        self.assertEqual(ledger['integration_of'], 'N734')
        self.assertEqual(validate_generated_bindings(PROJECT, {'symbols': symbols}),
                         {'errors': [], 'validated_methods': 2})

    def test_class_dispatch_cannot_use_projection_or_interface_abi(self):
        for mutation in ['legacy', 'enclosing', 'modifiers', 'field', 'descriptor', 'abstract']:
            record = binding_record(0)
            binding = record['generated_binding']
            if mutation == 'legacy': binding['method'] = 'java_method_shoot_0'
            elif mutation == 'enclosing': binding['java_enclosing_type'] = 'mindustry.entities.pattern'
            elif mutation == 'modifiers': binding['source_modifiers'] = ['default']
            elif mutation == 'field': binding['fields']['shots'] = 'float'
            elif mutation == 'descriptor': binding['resolved_signature']['resolved_parameter_types'][1] = 'BulletHandler'
            else:
                binding['implicit_noarg_constructor'] = False
                binding['constructor'] = {'kind': 'interface_abstract', 'abstract_source_indices': [1]}
            with self.subTest(mutation=mutation):
                self.assertTrue(validate_generated_bindings(PROJECT, {'symbols': {'selected': record}})['errors'])


if __name__ == '__main__':
    unittest.main()
