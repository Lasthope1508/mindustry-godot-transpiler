"""Closed LVar value binding; runtime dispatch/admission is a separate proof."""
import copy
import json
from pathlib import Path
import re
import tempfile
import unittest

from mindustry_port.emitter import emit_gdscript_classes
from mindustry_port.generated_bindings import validate_generated_bindings
from mindustry_port.java_signatures import selected_virtual_signature

ROOT = Path(__file__).resolve().parents[3]
PROJECT = ROOT / 'godot-mindustry'
RESOURCE = 'res://src/generated/classes/mindustry/logic/LVar.gd'
QUALIFIED = 'mindustry.logic.LVar'
JAVA = ROOT / 'mindustry-upstream/core/src/mindustry/logic/LVar.java'
FIELDS = dict(name='Variant', id='int', isobj='bool', constant='bool',
              objval='Variant', numval='float', syncTime='int')
CONSTRUCTORS = [dict(modifiers=['public'], name='LVar', parameters=parameters) for parameters in [
    [dict(name='name', type='String', varargs=False)],
    [dict(name='name', type='String', varargs=False), dict(name='id', type='int', varargs=False)],
    [dict(name='name', type='String', varargs=False), dict(name='id', type='int', varargs=False),
     dict(name='constant', type='boolean', varargs=False)],
]]


def constant(text, name):
    return json.loads(next(line.split(' := ', 1)[1] for line in text.splitlines()
                           if line.startswith('const ' + name + ' := ')))


def registry():
    methods = constant((PROJECT / RESOURCE.removeprefix('res://')).read_text(encoding='utf8'), 'JAVA_METHODS')
    symbols = {}
    for index in [1, 4]:
        method = methods[index]
        signature = selected_virtual_signature(QUALIFIED, method)
        owner = 'LVar.' + signature['method']
        symbols[method['name']] = dict(godot_owner=owner, generated_owner=owner, generated_binding=dict(
            resource=RESOURCE, java_qualified_name=QUALIFIED, java_enclosing_type='',
            dispatch_kind='java_signature_virtual', method=signature['method'], resolved_signature=signature,
            source_method=method['name'], source_index=index, source_params=[],
            source_modifiers=['public'], source_return_type=method['return_type'],
            return_type='Variant', static=False, fields=copy.deepcopy(FIELDS),
            completion_transport=dict(resource='res://src/runtime/JavaCompletion.gd',
                normal='NORMAL_VALUE', abrupt='THROW',
                normal_value_type='java.lang.Object' if index == 1 else 'double'),
            implicit_noarg_constructor=False,
            constructor=dict(kind='lvar_source_defaulted_chain', source_overloads=copy.deepcopy(CONSTRUCTORS))))
    return {'symbols': symbols}


class GeneratedValueBindingTests(unittest.TestCase):
    def copied_project(self, root):
        for relative in [RESOURCE.removeprefix('res://'), 'src/runtime/JavaCompletion.gd']:
            target = root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes((PROJECT / relative).read_bytes())
        return root / RESOURCE.removeprefix('res://')

    def test_actual_source_value_bindings_preserve_source_and_physical_categories(self):
        self.assertEqual(validate_generated_bindings(PROJECT, registry()), {'errors': [], 'validated_methods': 2})

    def test_value_transport_is_required_exact_and_per_source_return(self):
        for name in ['obj', 'num']:
            for mutation in ['missing', 'normal', 'abrupt', 'resource', 'payload', 'extra', 'physical']:
                data = registry()
                binding = data['symbols'][name]['generated_binding']
                if mutation == 'missing':
                    del binding['completion_transport']
                elif mutation == 'physical':
                    binding['return_type'] = 'float'
                else:
                    transport = binding['completion_transport']
                    if mutation == 'normal': transport['normal'] = 'NORMAL_VOID'
                    elif mutation == 'abrupt': transport['abrupt'] = 'NORMAL_VALUE'
                    elif mutation == 'resource': transport['resource'] = 'res://src/runtime/Other.gd'
                    elif mutation == 'payload': transport['normal_value_type'] = 'double' if name == 'obj' else 'java.lang.Object'
                    else: transport['extra'] = True
                with self.subTest(name=name, mutation=mutation):
                    self.assertTrue(validate_generated_bindings(PROJECT, data)['errors'])

    def test_binding_identity_signature_and_legacy_dispatch_cannot_be_forged(self):
        for field, value in [('source_index', 4), ('source_method', 'num'), ('source_modifiers', []),
                             ('dispatch_kind', 'indexed_wrapper'), ('method', 'java_method_obj_1'),
                             ('java_qualified_name', 'mindustry.logic.Other'), ('static', True),
                             ('source_return_type', 'double'), ('java_enclosing_type', 'mindustry.logic')]:
            data = registry()
            data['symbols']['obj']['generated_binding'][field] = value
            with self.subTest(field=field):
                self.assertTrue(validate_generated_bindings(PROJECT, data)['errors'])

    def test_source_constructor_forgery_rejected_even_when_binding_agrees(self):
        for mutation in ['drop', 'order', 'visibility', 'name', 'type']:
            data = registry()
            constructors = copy.deepcopy(CONSTRUCTORS)
            if mutation == 'drop': constructors.pop()
            elif mutation == 'order': constructors.reverse()
            elif mutation == 'visibility': constructors[0]['modifiers'] = ['private']
            elif mutation == 'name': constructors[0]['parameters'][0]['name'] = 'other'
            else: constructors[2]['parameters'][1]['type'] = 'long'
            for record in data['symbols'].values():
                record['generated_binding']['constructor']['source_overloads'] = constructors
            with self.subTest(mutation=mutation), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                target = self.copied_project(root)
                text = target.read_text(encoding='utf8')
                text = re.sub(r'^const JAVA_CONSTRUCTORS := .*$',
                              'const JAVA_CONSTRUCTORS := ' + json.dumps(constructors), text, flags=re.M)
                target.write_text(text, encoding='utf8')
                self.assertTrue(validate_generated_bindings(root, data)['errors'])

    def test_physical_allocation_retains_required_name_and_exact_defaults(self):
        original = 'func _init(name: Variant, id: int = -1, constant: bool = false):'
        for replacement in ['func _init(_args: Array = []):',
                            'func _init(name: Variant = null, id: int = -1, constant: bool = false):',
                            'func _init(name: Variant, id: int = 0, constant: bool = false):',
                            'func _init(name: Variant, id: int = -1, constant: bool = true):']:
            with self.subTest(replacement=replacement), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                target = self.copied_project(root)
                text = target.read_text(encoding='utf8')
                self.assertEqual(text.count(original), 1)
                target.write_text(text.replace(original, replacement), encoding='utf8')
                self.assertTrue(validate_generated_bindings(root, registry())['errors'])

    def test_long_cannot_be_retyped_by_a_self_consistent_field_forgery(self):
        for kind, storage in [('double', 'float'), ('Object', 'Variant')]:
            data = registry()
            for record in data['symbols'].values():
                record['generated_binding']['fields']['syncTime'] = storage
            with self.subTest(kind=kind), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                target = self.copied_project(root)
                text = target.read_text(encoding='utf8')
                fields = constant(text, 'JAVA_FIELDS')
                next(field for field in fields if field['name'] == 'syncTime')['type'] = kind
                text = re.sub(r'^const JAVA_FIELDS := .*$', 'const JAVA_FIELDS := ' + json.dumps(fields), text, flags=re.M)
                text = text.replace('var syncTime: int = 0', 'var syncTime: ' + storage + ' = 0')
                target.write_text(text, encoding='utf8')
                self.assertTrue(validate_generated_bindings(root, data)['errors'])

    def test_source_primitive_cannot_be_laundered_as_reference_field(self):
        for source_type in ['long', 'int', 'byte', 'short', 'char']:
            data = registry()
            data['symbols']['obj']['generated_binding']['reference_field_types'] = {source_type: 'Object'}
            with self.subTest(source_type=source_type):
                self.assertTrue(validate_generated_bindings(PROJECT, data)['errors'])

    def test_guarded_emitter_produces_direct_value_bodies_and_exact_source_metadata(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / 'source/mindustry/logic/LVar.java'
            source.parent.mkdir(parents=True)
            source.write_bytes(JAVA.read_bytes())
            output = root / 'classes'
            result = emit_gdscript_classes(root/'source', output)
            self.assertEqual(result['failures'], [])
            text = (output/'mindustry/logic/LVar.gd').read_text(encoding='utf8')
        self.assertIn('const JAVA_QUALIFIED_NAME := "mindustry.logic.LVar"', text)
        self.assertIn('const JAVA_ENCLOSING_TYPE := ""', text)
        self.assertEqual(constant(text, 'JAVA_CONSTRUCTORS'), CONSTRUCTORS)
        self.assertEqual(constant(text, 'JAVA_RESOLVED_SIGNATURES'), [
            registry()['symbols'][name]['generated_binding']['resolved_signature'] for name in ['obj', 'num']])
        for name in ['obj', 'num']:
            declaration = 'func java_invoke_' + name + '__(_args: Array = []) -> Variant:'
            self.assertEqual(text.count(declaration), 1)
            body = re.search(r'^' + re.escape(declaration) + r'\n((?:[\t ].*\n|\n)*)', text, re.M).group(1)
            self.assertIn('.normal_value(', body)
            self.assertNotIn('java_method_' + name + '_', body)
            self.assertIn('objval', body)
        self.assertLess(text.index('func java_invoke_obj__'), text.index('func java_method_obj_1'))
        self.assertLess(text.index('func java_invoke_num__'), text.index('func java_method_num_4'))


if __name__ == '__main__':
    unittest.main()
