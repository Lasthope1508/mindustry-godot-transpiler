"""Draft RED: exact LVar value signatures, not full value-ABI acceptance.

Prepared outside the repository while its frozen gate runs. Move into the
normal tests directory only after terminal acceptance and scope review.
No N allocation or additional source-method credit belongs to this test.
"""
import copy
import json
from pathlib import Path
import unittest

from mindustry_port.java_signatures import (
    selected_virtual_class_contract,
    selected_virtual_signature,
)

PROJECT = Path(__file__).resolve().parents[3] / 'godot-mindustry'
QUALIFIED = 'mindustry.logic.LVar'
RESOURCE = 'res://src/generated/classes/mindustry/logic/LVar.gd'


def source_methods(resource):
    text = (PROJECT / resource.removeprefix('res://')).read_text(encoding='utf8')
    if resource == 'res://src/generated/classes/mindustry/entities/pattern/ShootSpread.gd':
        prefix = 'const JAVA_METADATA_mindustry_entities_pattern_ShootSpread := '
        metadata = json.loads(next(line[len(prefix):] for line in text.splitlines()
                                   if line.startswith(prefix)))
        if metadata['JAVA_QUALIFIED_NAME'] != 'mindustry.entities.pattern.ShootSpread':
            raise AssertionError('wrong inherited declaration container')
        return metadata['JAVA_METHODS']
    return json.loads(next(line.split(' := ', 1)[1] for line in text.splitlines()
                           if line.startswith('const JAVA_METHODS := ')))


class LVarValueSelectedSignatureTests(unittest.TestCase):
    def test_exact_obj_and_num_source_signatures_are_distinct(self):
        methods = source_methods(RESOURCE)
        for index, name, result in [(1, 'obj', 'Object'), (4, 'num', 'double')]:
            with self.subTest(index=index, name=name):
                self.assertEqual(methods[index], {
                    'modifiers': ['public'], 'name': name,
                    'parameters': [], 'return_type': result,
                })
                self.assertEqual(selected_virtual_signature(QUALIFIED, methods[index]), {
                    'method': 'java_invoke_' + name + '__',
                    'resolved_parameter_types': [],
                    'source_descriptor': QUALIFIED + '.' + name + '()',
                })

    def test_lvar_class_contract_selects_only_exact_value_declarations(self):
        self.assertEqual(selected_virtual_class_contract(QUALIFIED), {
            'kind': 'class', 'modifiers': ['public'], 'indices': [1, 4],
            'resource': RESOURCE,
        })

    def test_each_value_signature_rejects_independent_declaration_mutants(self):
        methods = source_methods(RESOURCE)
        for index in [1, 4]:
            original = methods[index]
            for mutation in ['return_type', 'static', 'private', 'argument', 'varargs', 'name']:
                method = copy.deepcopy(original)
                if mutation == 'return_type':
                    method['return_type'] = 'double' if index == 1 else 'Object'
                elif mutation == 'static':
                    method['modifiers'] = ['public', 'static']
                elif mutation == 'private':
                    method['modifiers'] = ['private']
                elif mutation in ['argument', 'varargs']:
                    method['parameters'] = [{
                        'name': 'value', 'type': 'Object',
                        'varargs': mutation == 'varargs',
                    }]
                else:
                    method['name'] = 'numi'
                with self.subTest(index=index, mutation=mutation):
                    with self.assertRaises(ValueError):
                        selected_virtual_signature(QUALIFIED, method)

    def test_value_selection_is_not_a_general_nonvoid_or_other_owner_escape(self):
        methods = source_methods(RESOURCE)
        for index, method in enumerate(methods):
            if index in [1, 4]:
                continue
            with self.subTest(index=index):
                with self.assertRaises(ValueError):
                    selected_virtual_signature(QUALIFIED, method)
        for owner in ['mindustry.logic.Other', 'mindustry.logic.LVar.Child']:
            with self.subTest(owner=owner):
                with self.assertRaises(ValueError):
                    selected_virtual_signature(owner, methods[1])

    def test_existing_shoot_descriptors_remain_exact(self):
        prefix = 'mindustry.entities.pattern.'
        handler = prefix + 'ShootPattern.BulletHandler'
        cases = [
            (prefix + 'ShootPattern', 0, ['int', handler, 'java.lang.Runnable'],
             'java_invoke_shoot__int_BulletHandler_Runnable'),
            (prefix + 'ShootPattern', 1, ['int', handler],
             'java_invoke_shoot__int_BulletHandler'),
            (prefix + 'ShootSpread', 1, ['int', handler, 'java.lang.Runnable'],
             'java_invoke_shoot__int_BulletHandler_Runnable'),
            (handler, 0, ['float', 'float', 'float', 'float'],
             'java_invoke_shoot__float_float_float_float'),
            (handler, 1, ['float', 'float', 'float', 'float', 'mindustry.entities.Mover'],
             'java_invoke_shoot__float_float_float_float_Mover'),
        ]
        for owner, index, resolved, physical in cases:
            resource = 'res://src/generated/classes/' + owner.replace('.', '/') + '.gd'
            with self.subTest(owner=owner, index=index):
                self.assertEqual(selected_virtual_signature(owner, source_methods(resource)[index]), {
                    'method': physical, 'resolved_parameter_types': resolved,
                    'source_descriptor': owner + '.shoot(' + ','.join(resolved) + ')',
                })


if __name__ == '__main__':
    unittest.main()
