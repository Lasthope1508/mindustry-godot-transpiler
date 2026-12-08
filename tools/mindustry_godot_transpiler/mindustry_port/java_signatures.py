"""Closed source-qualified dispatch table for selected real Java overloads.

Local AST indices describe declarations, not virtual identities. Historical
java_method_* projection APIs are never selected by this table. Extending the
supported family requires source guards, registration and native proof.
"""

_BULLET_HANDLER = 'mindustry.entities.pattern.ShootPattern.BulletHandler'
_SHOOT_PATTERN = 'mindustry.entities.pattern.ShootPattern'
_SIGNATURES = {
    (_SHOOT_PATTERN, 'shoot', ('int', 'BulletHandler', 'Runnable')):
        ('java_invoke_shoot__int_BulletHandler_Runnable',
         ('int', _BULLET_HANDLER, 'java.lang.Runnable')),
    (_SHOOT_PATTERN, 'shoot', ('int', 'BulletHandler')):
        ('java_invoke_shoot__int_BulletHandler', ('int', _BULLET_HANDLER)),
    (_BULLET_HANDLER, 'shoot', ('float', 'float', 'float', 'float')):
        ('java_invoke_shoot__float_float_float_float', ('float', 'float', 'float', 'float')),
    (_BULLET_HANDLER, 'shoot', ('float', 'float', 'float', 'float', 'Mover')):
        ('java_invoke_shoot__float_float_float_float_Mover',
         ('float', 'float', 'float', 'float', 'mindustry.entities.Mover')),
}


def selected_virtual_class_contract(java_qualified_name: str) -> dict:
    contracts = {
        _BULLET_HANDLER: {'kind': 'interface', 'modifiers': ['default'], 'indices': [0, 1],
            'resource': 'res://src/generated/classes/mindustry/entities/pattern/ShootPattern/BulletHandler.gd'},
        _SHOOT_PATTERN: {'kind': 'class', 'modifiers': ['public'], 'indices': [0, 1],
            'resource': 'res://src/generated/classes/mindustry/entities/pattern/ShootPattern.gd'},
    }
    if java_qualified_name not in contracts:
        raise ValueError('unsupported source-qualified virtual class')
    return contracts[java_qualified_name]


def selected_virtual_signature(java_qualified_name: str, source_method: dict) -> dict:
    parameters = source_method.get('parameters', [])
    key = (java_qualified_name, source_method.get('name'), tuple(p.get('type') for p in parameters))
    if (key not in _SIGNATURES or 'static' in source_method.get('modifiers', [])
        or source_method.get('return_type') not in ('', 'void')
        or any(p.get('varargs') for p in parameters)):
        raise ValueError('unsupported source-qualified virtual signature')
    method, resolved = _SIGNATURES[key]
    return {'method': method, 'resolved_parameter_types': list(resolved),
            'source_descriptor': java_qualified_name + '.shoot(' + ','.join(resolved) + ')'}
