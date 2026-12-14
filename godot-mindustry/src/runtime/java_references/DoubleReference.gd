# Selected OpenJDK17 Double constructors/equals; zero Mindustry method credit.
# Source private-final value is immutable through the supported source ABI.
# Host reflective writes are outside this ABI; hashes do not seal object state.
# Source superclass is Number; physical layout does not claim its implementation.
extends RefCounted

const Completion = preload("res://src/runtime/JavaCompletion.gd")
const Failure = preload("res://src/runtime/JavaInfrastructureFailure.gd")
const RESOURCE := "res://src/runtime/java_references/DoubleReference.gd"
const JAVA_QUALIFIED_NAME := "java.lang.Double"
const JAVA_SOURCE_SUPERCLASS := "java.lang.Number"
const SOURCE_SHA256 := "5db931464cde092ba06d8dd11fcb61b5177a64169a9f2b55f27aaa2442b098be"
const CONSTRUCTORS := ["java.lang.Double.<init>(double)"]

var _constructed: bool = false
var _value: float = 0.0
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
	if typeof(descriptor) != TYPE_STRING or descriptor not in CONSTRUCTORS:
		return Failure.new("unsupported_constructor_descriptor", str(descriptor))
	if typeof(args) != TYPE_ARRAY or args.size() != 1 or typeof(args[0]) != TYPE_FLOAT:
		return Failure.new("unsupported_constructor_arguments", str(descriptor))
	var value: float = args[0]
	_value = value
	_selected_descriptor = descriptor
	_constructed = true
	return Completion.normal_void()


func adapter_is_constructed() -> bool:
	if get_script() != load(RESOURCE) or not _constructed or _selected_descriptor not in CONSTRUCTORS:
		return false
	return true


func adapter_selected_descriptor() -> String:
	return _selected_descriptor


func adapter_payload_bytes_copy() -> PackedByteArray:
	var bytes := PackedByteArray()
	if not adapter_is_constructed():
		return bytes
	bytes.resize(8)
	bytes.encode_double(0, _value)
	return bytes


func _canonical_bits() -> PackedByteArray:
	if is_nan(_value):
		return "000000000000f87f".hex_decode()
	return adapter_payload_bytes_copy()


func java_invoke_equals__java_lang_Object(_args: Array = []) -> Variant:
	if not adapter_is_constructed():
		return Failure.new("unconstructed_reference", "java.lang.Double.equals(java.lang.Object)")
	if _args.size() != 1:
		return Failure.new("unsupported_argument_arity", "java.lang.Double.equals(java.lang.Object)")
	var obj: Variant = _args[0]
	if obj != null:
		if typeof(obj) != TYPE_OBJECT:
			return Failure.new("unsupported_reference_argument", "java.lang.Double.equals(java.lang.Object)")
		var dispatch: Script = load("res://src/runtime/JavaEqualsDispatch.gd")
		var cohort: Script = load("res://src/generated/value_dispatch/JavaEqualsCohort.gd")
		if not dispatch._admitted(obj, cohort.ENTRIES):
			return Failure.new("unsupported_reference_argument", "java.lang.Double.equals(java.lang.Object)")
	if obj == null or obj.get_script() != load(RESOURCE):
		return Completion.normal_value(false)
	return Completion.normal_value(_canonical_bits() == obj._canonical_bits())
