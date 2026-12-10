"""Closed source-qualified dispatch table for selected real Java overloads.

Local AST indices describe declarations, not virtual identities. Historical
java_method_* projection APIs are never selected by this table. Extending the
supported family requires source guards, registration and native proof.
"""

_BULLET_HANDLER = 'mindustry.entities.pattern.ShootPattern.BulletHandler'
_SHOOT_PATTERN = 'mindustry.entities.pattern.ShootPattern'
_SHOOT_SPREAD = 'mindustry.entities.pattern.ShootSpread'
_LVAR = 'mindustry.logic.LVar'
_SIGNATURES = {
    (_LVAR, 'obj', ()): ('java_invoke_obj__', ()),
    (_LVAR, 'num', ()): ('java_invoke_num__', ()),
    (_SHOOT_SPREAD, 'shoot', ('int', 'BulletHandler', 'Runnable')):
        ('java_invoke_shoot__int_BulletHandler_Runnable',
         ('int', _BULLET_HANDLER, 'java.lang.Runnable')),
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

# Value selection is closed to these exact declarations. It does not admit an
# arbitrary non-void method or establish its physical completion transport.
_VALUE_RETURN_TYPES = {
    (_LVAR, 'obj', ()): 'Object',
    (_LVAR, 'num', ()): 'double',
}


def selected_virtual_class_contract(java_qualified_name: str) -> dict:
    contracts = {
        _LVAR: {'kind': 'class', 'modifiers': ['public'], 'indices': [1, 4],
            'resource': 'res://src/generated/classes/mindustry/logic/LVar.gd'},
        _BULLET_HANDLER: {'kind': 'interface', 'modifiers': ['default'], 'indices': [0, 1],
            'resource': 'res://src/generated/classes/mindustry/entities/pattern/ShootPattern/BulletHandler.gd'},
        _SHOOT_PATTERN: {'kind': 'class', 'modifiers': ['public'], 'indices': [0, 1],
            'resource': 'res://src/generated/classes/mindustry/entities/pattern/ShootPattern.gd'},
        _SHOOT_SPREAD: {'kind': 'class', 'modifiers': ['public'], 'indices': [1],
            'resource': 'res://src/generated/classes/mindustry/entities/pattern/ShootSpread.gd'},
    }
    if java_qualified_name not in contracts:
        raise ValueError('unsupported source-qualified virtual class')
    return contracts[java_qualified_name]


def selected_inherited_metadata_contract(resource: str) -> dict | None:
    if resource != 'res://src/generated/classes/mindustry/entities/pattern/ShootSpread.gd':
        return None
    return {'container': 'JAVA_METADATA_mindustry_entities_pattern_ShootSpread',
        'qualified_name': _SHOOT_SPREAD,
        'package': 'mindustry.entities.pattern', 'enclosing_type': '',
        'constructors': [
            {'modifiers': ['public'], 'name': 'ShootSpread', 'parameters': [
                {'name': 'shots', 'type': 'int', 'varargs': False},
                {'name': 'spread', 'type': 'float', 'varargs': False}]},
            {'modifiers': ['public'], 'name': 'ShootSpread', 'parameters': []}],
        'dispatch_by_index': {0: 'indexed_wrapper', 1: 'java_signature_virtual'},
        'forbidden_local_methods': ['java_method_shoot_1'],
        'base_resource': 'res://src/generated/classes/mindustry/entities/pattern/ShootPattern.gd',
        'base_binding_symbol': 'source_shoot_pattern_actual.shoot3',
        'base_qualified_name': _SHOOT_PATTERN,
        'base_method': 'java_invoke_shoot__int_BulletHandler_Runnable',
        'fields': {'shots': 'int', 'firstShotDelay': 'float', 'shotDelay': 'float'}}


def selected_value_binding_contract(java_qualified_name: str, source_index: int) -> dict | None:
    """Pinned LVar ABI facts, independent of supplied binding/resource metadata.

    The existing defaulted physical constructor represents the three exact
    source delegations; it is not the overload-array allocation used by shoot.
    Runtime receiver admission and payload validation remain separate gates.
    """
    if java_qualified_name != _LVAR or type(source_index) is not int or source_index not in (1, 4):
        return None
    name, result = ('obj', 'Object') if source_index == 1 else ('num', 'double')
    parameters = [
        {'name': 'name', 'type': 'String', 'varargs': False},
        {'name': 'id', 'type': 'int', 'varargs': False},
        {'name': 'constant', 'type': 'boolean', 'varargs': False},
    ]
    constructors = [{'modifiers': ['public'], 'name': 'LVar', 'parameters': parameters[:count]}
                    for count in (1, 2, 3)]
    fields = [('name', 'String'), ('id', 'int'), ('isobj', 'boolean'),
              ('constant', 'boolean'), ('objval', 'Object'), ('numval', 'double'), ('syncTime', 'long')]
    return {
        'source_method': {'modifiers': ['public'], 'name': name, 'parameters': [], 'return_type': result},
        'source_fields': [{'name': field, 'type': kind, 'modifiers': ['final', 'public'] if field == 'name' else ['public']}
                          for field, kind in fields],
        'fields': {'name': 'Variant', 'id': 'int', 'isobj': 'bool', 'constant': 'bool',
                   'objval': 'Variant', 'numval': 'float', 'syncTime': 'int'},
        'constructors': constructors,
        'constructor_binding': {'kind': 'lvar_source_defaulted_chain', 'source_overloads': constructors},
        'constructor_declaration': 'func _init(name: Variant, id: int = -1, constant: bool = false):',
        'completion_transport': {'resource': 'res://src/runtime/JavaCompletion.gd',
            'normal': 'NORMAL_VALUE', 'abrupt': 'THROW',
            'normal_value_type': 'java.lang.Object' if source_index == 1 else 'double'},
    }


def selected_virtual_signature(java_qualified_name: str, source_method: dict) -> dict:
    parameters = source_method.get('parameters', [])
    key = (java_qualified_name, source_method.get('name'), tuple(p.get('type') for p in parameters))
    value_return = _VALUE_RETURN_TYPES.get(key)
    allowed_returns = (value_return,) if value_return is not None else ('', 'void')
    if (key not in _SIGNATURES or 'static' in source_method.get('modifiers', [])
        or source_method.get('return_type') not in allowed_returns
        or (value_return is not None and source_method.get('modifiers') != ['public'])
        or any(p.get('varargs') for p in parameters)):
        raise ValueError('unsupported source-qualified virtual signature')
    method, resolved = _SIGNATURES[key]
    return {'method': method, 'resolved_parameter_types': list(resolved),
            'source_descriptor': java_qualified_name + '.' + source_method['name'] + '(' + ','.join(resolved) + ')'}
