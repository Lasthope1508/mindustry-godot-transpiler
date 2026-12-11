# Selected OpenJDK17 Integer constructor/getter/equals; zero Mindustry credit.
# Private-final value is immutable through the reviewed source ABI.
# Raw host reflection is outside this ABI; source hashes do not seal state.
# Physical RefCounted layout does not implement the canonical Number hierarchy.
extends RefCounted

const Completion = preload("res://src/runtime/JavaCompletion.gd")
const Failure = preload("res://src/runtime/JavaInfrastructureFailure.gd")
const RESOURCE := "res://src/runtime/java_references/IntegerReference.gd"
const JAVA_QUALIFIED_NAME := "java.lang.Integer"
const JAVA_SOURCE_SUPERCLASS := "java.lang.Number"
const SOURCE_SHA256 := "340bb9c7efed986dbc12dfaee9488052de07d48640aa5020e2bbb302a8408ee1"
const CONSTRUCTOR := "java.lang.Integer.<init>(int)"

var _constructed: bool = false
var _value: int = 0
var _selected_descriptor: String = ""


static func allocate_selected(descriptor: Variant, args: Variant) -> Variant:
	var allocated_reference: Object = load(RESOURCE).new()
	var result: Variant = allocated_reference.construct_selected(descriptor, args)
	if result.get_script() == Failure:
		return result
	return Completion.normal_value(allocated_reference)


func construct_selected(descriptor: Variant, args: Variant) -> Variant:
	if get_script() != load(RESOURCE) or _constructed:
		return Failure.new("unsupported_reference_construction", str(descriptor))
	if typeof(descriptor) != TYPE_STRING or descriptor != CONSTRUCTOR:
		return Failure.new("unsupported_constructor_descriptor", str(descriptor))
	if typeof(args) != TYPE_ARRAY or args.size() != 1 or typeof(args[0]) != TYPE_INT:
		return Failure.new("unsupported_constructor_arguments", str(descriptor))
	var value: int = args[0]
	if value < -2147483648 or value > 2147483647:
		return Failure.new("unsupported_source_int32_payload", str(descriptor))
	_value = value
	_selected_descriptor = descriptor
	_constructed = true
	return Completion.normal_void()


func adapter_is_constructed() -> bool:
	return get_script() == load(RESOURCE) and _constructed and _selected_descriptor == CONSTRUCTOR and _value >= -2147483648 and _value <= 2147483647


func adapter_selected_descriptor() -> String:
	return _selected_descriptor


func adapter_payload_bytes_copy() -> PackedByteArray:
	var bytes := PackedByteArray()
	if not adapter_is_constructed():
		return bytes
	bytes.resize(4)
	bytes.encode_s32(0, _value)
	return bytes


func java_invoke_intValue__(_args: Array = []) -> Variant:
	if not adapter_is_constructed() or not _args.is_empty():
		return Failure.new("unsupported_selected_getter", "java.lang.Integer.intValue()")
	return Completion.normal_value(_value)


func java_invoke_equals__java_lang_Object(_args: Array = []) -> Variant:
	if not adapter_is_constructed() or _args.size() != 1:
		return Failure.new("unsupported_reference_equals", "java.lang.Integer.equals(java.lang.Object)")
	var obj: Variant = _args[0]
	if obj != null:
		if typeof(obj) != TYPE_OBJECT:
			return Failure.new("unsupported_reference_argument", "java.lang.Integer.equals(java.lang.Object)")
		var dispatch: Script = load("res://src/runtime/JavaEqualsDispatch.gd")
		var cohort: Script = load("res://src/generated/value_dispatch/JavaEqualsCohort.gd")
		if not dispatch._admitted(obj, cohort.ENTRIES):
			return Failure.new("unsupported_reference_argument", "java.lang.Integer.equals(java.lang.Object)")
	if obj == null or obj.get_script() != load(RESOURCE):
		return Completion.normal_value(false)
	var left_value: Variant = _value
	var other_value: Variant = obj.java_invoke_intValue__()
	return Completion.normal_value(left_value == other_value.payload)
