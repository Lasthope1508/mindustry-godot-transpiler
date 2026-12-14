"""Pinned selected Integer/Long/Boolean prerequisites; zero Mindustry credit.

No VM-owned Number runtime, implicit primitive conversions or String support.
"""
import hashlib
from pathlib import Path

from .boxed_float_references import _selected_constructor_local

_PINS = {
    'Integer': '340bb9c7efed986dbc12dfaee9488052de07d48640aa5020e2bbb302a8408ee1',
    'Long': '5eac0a18854cc07fa530a6a41d8bcefba46ec576310dccd915e1fec96c603e28',
    'Boolean': '98ccfbdf51b8504de5fb887bf7047a19e1e404f7b20055f9d6c9e0fab8677511',
}
_PRIMITIVES = {'Integer': 'int', 'Long': 'long', 'Boolean': 'boolean'}
_GETTERS = {'Integer': 'intValue', 'Long': 'longValue', 'Boolean': 'booleanValue'}


def source_authority():
    return {name: dict(java_class='java.lang.' + name,
        java_superclass='java.lang.Object' if name == 'Boolean' else 'java.lang.Number',
        final=True, constructors=['(' + _PRIMITIVES[name] + ')'], selected_getter=_GETTERS[name] + '()',
        source_sha256=pin, source_path='java.base/java/lang/' + name + '.java',
        field='private final ' + _PRIMITIVES[name] + ' value;',
        physical_layout='RefCounted selected reference adapter', claims_full_number_implementation=False)
        for name, pin in _PINS.items()}


def validate_authority(authority):
    if authority != source_authority():
        raise ValueError('selected scalar differs from reviewed source authority')


def _validate_sources(project):
    directory = Path(project).parent / 'tools/mindustry_godot_transpiler/fixtures/jdk17_selected_scalar_references'
    for name, pin in _PINS.items():
        raw = (directory / (name + '.java')).read_bytes().replace(b'\r\n', b'\n')
        if hashlib.sha256(raw).hexdigest() != pin:
            raise ValueError(name + ' differs from reviewed source authority')


def render_allocation_call(expression, local_types):
    contracts = {name: ['(' + primitive + ')'] for name, primitive in _PRIMITIVES.items()}
    name, primitive, argument = _selected_constructor_local(expression, local_types, contracts)
    return ('load("res://src/runtime/java_references/' + name + 'Reference.gd")'
            '.allocate_selected("java.lang.' + name + '.<init>(' + primitive + ')", [' + argument + '])')


def render_adapters(project):
    _validate_sources(project)
    return {'src/runtime/java_references/' + name + 'Reference.gd': _render_adapter(name) for name in _PINS}


def validate_runtime_adapters(project):
    expected = render_adapters(project)
    for relative, text in expected.items():
        if (Path(project) / relative).read_text(encoding='utf8') != text:
            raise ValueError(relative + ' differs from independently reviewed source adapter')
    return expected


def _render_adapter(name):
    boolean = name == 'Boolean'
    primitive = _PRIMITIVES[name]
    getter = _GETTERS[name]
    descriptor = 'java.lang.' + name + '.<init>(' + primitive + ')'
    width = 1 if boolean else 4 if name == 'Integer' else 8
    range_guard = ('\tif value < -2147483648 or value > 2147483647:\n'
                   '\t\treturn Failure.new("unsupported_source_int32_payload", str(descriptor))\n') if name == 'Integer' else ''
    bytes_write = '\tbytes[0] = 1 if _value else 0' if boolean else '\tbytes.' + ('encode_s32' if name == 'Integer' else 'encode_s64') + '(0, _value)'
    return f'''# Selected OpenJDK17 {name} constructor/getter/equals; zero Mindustry credit.
# Private-final value is immutable through the reviewed source ABI.
# Raw host reflection is outside this ABI; source hashes do not seal state.
# Physical RefCounted layout does not implement the canonical Number hierarchy.
extends RefCounted

const Completion = preload("res://src/runtime/JavaCompletion.gd")
const Failure = preload("res://src/runtime/JavaInfrastructureFailure.gd")
const RESOURCE := "res://src/runtime/java_references/{name}Reference.gd"
const JAVA_QUALIFIED_NAME := "java.lang.{name}"
const JAVA_SOURCE_SUPERCLASS := "{'java.lang.Object' if boolean else 'java.lang.Number'}"
const SOURCE_SHA256 := "{_PINS[name]}"
const CONSTRUCTOR := "{descriptor}"

var _constructed: bool = false
var _value: {'bool = false' if boolean else 'int = 0'}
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
\tif typeof(descriptor) != TYPE_STRING or descriptor != CONSTRUCTOR:
\t\treturn Failure.new("unsupported_constructor_descriptor", str(descriptor))
\tif typeof(args) != TYPE_ARRAY or args.size() != 1 or typeof(args[0]) != {'TYPE_BOOL' if boolean else 'TYPE_INT'}:
\t\treturn Failure.new("unsupported_constructor_arguments", str(descriptor))
\tvar value: {'bool' if boolean else 'int'} = args[0]
{range_guard}\t_value = value
\t_selected_descriptor = descriptor
\t_constructed = true
\treturn Completion.normal_void()


func adapter_is_constructed() -> bool:
\treturn get_script() == load(RESOURCE) and _constructed and _selected_descriptor == CONSTRUCTOR{' and _value >= -2147483648 and _value <= 2147483647' if name == 'Integer' else ''}


func adapter_selected_descriptor() -> String:
\treturn _selected_descriptor


func adapter_payload_bytes_copy() -> PackedByteArray:
\tvar bytes := PackedByteArray()
\tif not adapter_is_constructed():
\t\treturn bytes
\tbytes.resize({width})
{bytes_write}
\treturn bytes


func java_invoke_{getter}__(_args: Array = []) -> Variant:
\tif not adapter_is_constructed() or not _args.is_empty():
\t\treturn Failure.new("unsupported_selected_getter", "java.lang.{name}.{getter}()")
\treturn Completion.normal_value(_value)


func java_invoke_equals__java_lang_Object(_args: Array = []) -> Variant:
\tif not adapter_is_constructed() or _args.size() != 1:
\t\treturn Failure.new("unsupported_reference_equals", "java.lang.{name}.equals(java.lang.Object)")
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
\tvar left_value: Variant = _value
\tvar other_value: Variant = obj.java_invoke_{getter}__()
\treturn Completion.normal_value(left_value == other_value.payload)
'''
