"""Selected Java signature dispatch must retain actual interface identity."""
import json
from pathlib import Path
import tempfile
import unittest
from mindustry_port.generated_bindings import validate_generated_bindings
from mindustry_port.java_signatures import selected_virtual_signature

PROJECT = Path(__file__).resolve().parents[3] / 'godot-mindustry'
RESOURCE = 'res://src/generated/classes/mindustry/entities/pattern/ShootPattern/BulletHandler.gd'


def binding_record():
    text = (PROJECT / RESOURCE.removeprefix('res://')).read_text(encoding='utf8')
    methods = json.loads(next(line.split(' := ', 1)[1] for line in text.splitlines()
                             if line.startswith('const JAVA_METHODS := ')))
    qualified = 'mindustry.entities.pattern.ShootPattern.BulletHandler'
    signature = selected_virtual_signature(qualified, methods[0])
    owner = 'ShootPattern.BulletHandler.' + signature['method']
    binding = dict(resource=RESOURCE, java_qualified_name=qualified,
        java_enclosing_type='mindustry.entities.pattern.ShootPattern',
        dispatch_kind='java_signature_virtual', method=signature['method'],
        resolved_signature=signature, source_method='shoot', source_index=0,
        source_params=methods[0]['parameters'], source_return_type='void',
        source_modifiers=['default'], return_type='Variant', static=False, fields={},
        completion_transport=dict(resource='res://src/runtime/JavaCompletion.gd',
                                  normal='NORMAL_VOID', abrupt='THROW'),
        implicit_noarg_constructor=False,
        constructor=dict(kind='interface_abstract', abstract_source_indices=[1]))
    return dict(godot_owner=owner, generated_owner=owner, generated_binding=binding)


class GeneratedVirtualBindingTests(unittest.TestCase):
    def test_actual_default_and_abstract_contract_linked(self):
        result = validate_generated_bindings(PROJECT, {'symbols': {'selected': binding_record()}})
        self.assertEqual(result, {'errors': [], 'validated_methods': 1})

    def test_registration_uses_the_exact_verified_binding(self):
        from register_c08_bullet_handler_default import records, KEY
        symbols, ledger = records()
        self.assertEqual(symbols[KEY]['generated_binding'], binding_record()['generated_binding'])
        self.assertEqual(ledger['source_method_credit'], 0)
        self.assertEqual(ledger['integration_of'], 'N734')
        self.assertEqual(validate_generated_bindings(PROJECT, {'symbols': symbols}),
                         {'errors': [], 'validated_methods': 1})

    def test_cannot_replace_signature_or_abstract_contract(self):
        for mutation in ['method', 'descriptor', 'resolved_type', 'modifier', 'constructor', 'abstract_index', 'dispatch']:
            record = binding_record()
            binding = record['generated_binding']
            if mutation == 'method': binding['method'] = 'java_method_shoot_0'
            elif mutation == 'descriptor': binding['resolved_signature']['source_descriptor'] += 'other'
            elif mutation == 'resolved_type': binding['resolved_signature']['resolved_parameter_types'][0] = 'double'
            elif mutation == 'modifier': binding['source_modifiers'] = ['static']
            elif mutation == 'constructor': binding['implicit_noarg_constructor'] = True
            elif mutation == 'abstract_index': binding['constructor']['abstract_source_indices'] = [0]
            else: binding['dispatch_kind'] = 'unknown'
            with self.subTest(mutation=mutation):
                self.assertTrue(validate_generated_bindings(PROJECT, {'symbols': {'selected': record}})['errors'])

    def test_abstract_annotation_and_resolved_table_cannot_be_forged(self):
        original = (PROJECT / RESOURCE.removeprefix('res://')).read_text(encoding='utf8')
        for old, new in [('@abstract\nextends', 'extends'),
                         ('@abstract\nfunc ', 'func '),
                         ('mindustry.entities.Mover)', 'java.lang.Object)')]:
            with self.subTest(mutation=old), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                target = root / RESOURCE.removeprefix('res://')
                target.parent.mkdir(parents=True)
                self.assertIn(old, original)
                target.write_text(original.replace(old, new, 1), encoding='utf8')
                completion = root / 'src/runtime/JavaCompletion.gd'
                completion.parent.mkdir(parents=True)
                completion.write_bytes((PROJECT / 'src/runtime/JavaCompletion.gd').read_bytes())
                self.assertTrue(validate_generated_bindings(root, {'symbols': {'selected': binding_record()}})['errors'])


if __name__ == '__main__':
    unittest.main()
