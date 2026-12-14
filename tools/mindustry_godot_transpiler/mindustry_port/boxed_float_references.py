"""Selected pinned JDK reference prerequisites for Windows logic; zero credit.

Physical RefCounted layout does not implement the VM-owned Number hierarchy.
This closes only the listed source constructors/equals, not all JDK operations.
"""
import hashlib
from pathlib import Path
import re

import javalang

_PINS = {
    'Double': '5db931464cde092ba06d8dd11fcb61b5177a64169a9f2b55f27aaa2442b098be',
    'Float': 'db1a98b7ee5635a46d333b6ea1ac6664a14cdf64a3f2a2516cd9866781b12781',
}
_CONSTRUCTORS = {'Double': ['(double)'], 'Float': ['(float)', '(double)']}


def source_authority():
    return {name: dict(java_class='java.lang.' + name, java_superclass='java.lang.Number',
                      final=True, constructors=list(_CONSTRUCTORS[name]), source_sha256=pin,
                      source_path='java.base/java/lang/' + name + '.java',
                      field='private final ' + ('double' if name == 'Double' else 'float') + ' value;',
                      physical_layout='RefCounted selected reference adapter',
                      claims_full_number_implementation=False)
            for name, pin in _PINS.items()}


def validate_authority(authority):
    if authority != source_authority():
        raise ValueError('selected reference differs from reviewed source authority')


def _validate_sources(project):
    directory = Path(project).parent / 'tools/mindustry_godot_transpiler/fixtures/jdk17_selected_float_references'
    for name, pin in _PINS.items():
        raw = (directory / (name + '.java')).read_bytes().replace(b'\r\n', b'\n')
        if hashlib.sha256(raw).hexdigest() != pin:
            raise ValueError(name + ' differs from reviewed source authority')


def _selected_constructor_local(expression, local_types, constructors):
    """Shared strict AST shape guard; callers supply independently pinned families."""
    node = javalang.parse.parse_expression(expression)
    if (not isinstance(node, javalang.tree.ClassCreator) or node.body is not None
            or node.selectors or node.qualifier or node.prefix_operators or node.postfix_operators
            or getattr(node, 'constructor_type_arguments', None)):
        raise ValueError('unsupported selected source constructor expression')
    parts = []
    source_type = node.type
    while source_type is not None:
        if source_type.arguments:
            raise ValueError('unsupported selected source constructor type arguments')
        parts.append(source_type.name)
        source_type = source_type.sub_type
    qualified = '.'.join(parts)
    if qualified not in ['java.lang.' + name for name in constructors] or len(node.arguments) != 1:
        raise ValueError('unsupported selected source constructor')
    argument = node.arguments[0]
    if (not isinstance(argument, javalang.tree.MemberReference) or argument.qualifier
            or argument.selectors or argument.prefix_operators or argument.postfix_operators
            or not re.fullmatch(r'[A-Za-z_][A-Za-z_0-9]*', argument.member)
            or argument.member in {'self', 'var', 'const', 'func', 'class', 'match', 'return', 'new'}):
        raise ValueError('unsupported selected primitive expression')
    name = parts[-1]
    primitive = local_types.get(argument.member)
    if '(' + str(primitive) + ')' not in constructors[name]:
        raise ValueError('unsupported selected primitive type or conversion')
    return name, primitive, argument.member


def render_allocation_call(expression, local_types):
    """Lower selected source new after type resolution, never host numeric guessing.

    Implicit widening, imports/shadowing, expression side effects and other JDK
    constructors remain explicit unsupported source domains at this boundary.
    """
    name, primitive, argument = _selected_constructor_local(expression, local_types, _CONSTRUCTORS)
    return ('load("res://src/runtime/java_references/' + name + 'Reference.gd")'
            '.allocate_selected("java.lang.' + name + '.<init>(' + primitive + ')", [' + argument + '])')


def render_adapters(project):
    _validate_sources(project)
    return {'src/runtime/java_references/' + name + 'Reference.gd': _render_adapter(name)
            for name in _PINS}


def validate_runtime_adapters(project):
    expected = render_adapters(project)
    for relative, text in expected.items():
        if (Path(project) / relative).read_text(encoding='utf8') != text:
            raise ValueError(relative + ' differs from independently reviewed source adapter')
    return expected


def _render_adapter(name):
    narrow = name == 'Float'
    descriptors = ', '.join('"java.lang.' + name + '.<init>' + item + '"' for item in _CONSTRUCTORS[name])
    conversion = '''\tvar narrowed: float = PackedFloat32Array([value])[0]
\tif descriptor == "java.lang.Float.<init>(float)" and not is_nan(value) and value != narrowed:
\t\treturn Failure.new("unsupported_source_float_payload", str(descriptor))
\t_value = narrowed''' if narrow else '\t_value = value'
    invariant = '\treturn is_nan(_value) or _value == PackedFloat32Array([_value])[0]' if narrow else '\treturn true'
    width = 4 if narrow else 8
    encode = 'encode_float' if narrow else 'encode_double'
    nan = '0000c07f' if narrow else '000000000000f87f'
    return f'''# Selected OpenJDK17 {name} constructors/equals; zero Mindustry method credit.
# Source private-final value is immutable through the supported source ABI.
# Host reflective writes are outside this ABI; hashes do not seal object state.
# Source superclass is Number; physical layout does not claim its implementation.
extends RefCounted

const Completion = preload("res://src/runtime/JavaCompletion.gd")
const Failure = preload("res://src/runtime/JavaInfrastructureFailure.gd")
const RESOURCE := "res://src/runtime/java_references/{name}Reference.gd"
const JAVA_QUALIFIED_NAME := "java.lang.{name}"
const JAVA_SOURCE_SUPERCLASS := "java.lang.Number"
const SOURCE_SHA256 := "{_PINS[name]}"
const CONSTRUCTORS := [{descriptors}]

var _constructed: bool = false
var _value: float = 0.0
var _selected_descriptor: String = ""


static func allocate_selected(descriptor: Variant, args: Variant) -> Variant:
\tvar allocated_reference: Object = load(RESOURCE).new()
\tvar result: Variant = allocated_reference.construct_selected(descriptor, args)
\tif result.get_script() == Failure:
\t\treturn result
\treturn Completion.normal_value(allocated_reference)


func construct_selected(descriptor: Variant, args: Variant) -> Variant:
\tif get_script() != load(RESOURCE) or _constructed:
\t\treturn Failure.new("unsupported_reference_construction", str(descriptor))
\tif typeof(descriptor) != TYPE_STRING or descriptor not in CONSTRUCTORS:
\t\treturn Failure.new("unsupported_constructor_descriptor", str(descriptor))
\tif typeof(args) != TYPE_ARRAY or args.size() != 1 or typeof(args[0]) != TYPE_FLOAT:
\t\treturn Failure.new("unsupported_constructor_arguments", str(descriptor))
\tvar value: float = args[0]
{conversion}
\t_selected_descriptor = descriptor
\t_constructed = true
\treturn Completion.normal_void()


func adapter_is_constructed() -> bool:
\tif get_script() != load(RESOURCE) or not _constructed or _selected_descriptor not in CONSTRUCTORS:
\t\treturn false
{invariant}


func adapter_selected_descriptor() -> String:
\treturn _selected_descriptor


func adapter_payload_bytes_copy() -> PackedByteArray:
\tvar bytes := PackedByteArray()
\tif not adapter_is_constructed():
\t\treturn bytes
\tbytes.resize({width})
\tbytes.{encode}(0, _value)
\treturn bytes


func _canonical_bits() -> PackedByteArray:
\tif is_nan(_value):
\t\treturn "{nan}".hex_decode()
\treturn adapter_payload_bytes_copy()


func java_invoke_equals__java_lang_Object(_args: Array = []) -> Variant:
\tif not adapter_is_constructed():
\t\treturn Failure.new("unconstructed_reference", "java.lang.{name}.equals(java.lang.Object)")
\tif _args.size() != 1:
\t\treturn Failure.new("unsupported_argument_arity", "java.lang.{name}.equals(java.lang.Object)")
\tvar obj: Variant = _args[0]
\tif obj != null:
\t\tif typeof(obj) != TYPE_OBJECT:
\t\t\treturn Failure.new("unsupported_reference_argument", "java.lang.{name}.equals(java.lang.Object)")
\t\tvar dispatch: Script = load("res://src/runtime/JavaEqualsDispatch.gd")
\t\tvar cohort: Script = load("res://src/generated/value_dispatch/JavaEqualsCohort.gd")
\t\tif not dispatch._admitted(obj, cohort.ENTRIES):
\t\t\treturn Failure.new("unsupported_reference_argument", "java.lang.{name}.equals(java.lang.Object)")
\tif obj == null or obj.get_script() != load(RESOURCE):
\t\treturn Completion.normal_value(false)
\treturn Completion.normal_value(_canonical_bits() == obj._canonical_bits())
'''
