# Selected OpenJDK17 Float constructors/equals; zero Mindustry method credit.
# Source private-final value is immutable through the supported source ABI.
# Host reflective writes are outside this ABI; hashes do not seal object state.
# Source superclass is Number; physical layout does not claim its implementation.
extends RefCounted

const Completion = preload("res://src/runtime/JavaCompletion.gd")
const Failure = preload("res://src/runtime/JavaInfrastructureFailure.gd")
const RESOURCE := "res://src/runtime/java_references/FloatReference.gd"
const JAVA_QUALIFIED_NAME := "java.lang.Float"
const JAVA_SOURCE_SUPERCLASS := "java.lang.Number"
const SOURCE_SHA256 := "db1a98b7ee5635a46d333b6ea1ac6664a14cdf64a3f2a2516cd9866781b12781"
const CONSTRUCTORS := ["java.lang.Float.<init>(float)", "java.lang.Float.<init>(double)"]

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
	var narrowed: float = PackedFloat32Array([value])[0]
	if descriptor == "java.lang.Float.<init>(float)" and not is_nan(value) and value != narrowed:
		return Failure.new("unsupported_source_float_payload", str(descriptor))
	_value = narrowed
	_selected_descriptor = descriptor
	_constructed = true
	return Completion.normal_void()


func adapter_is_constructed() -> bool:
	if get_script() != load(RESOURCE) or not _constructed or _selected_descriptor not in CONSTRUCTORS:
		return false
	return is_nan(_value) or _value == PackedFloat32Array([_value])[0]


func adapter_selected_descriptor() -> String:
	return _selected_descriptor


func adapter_payload_bytes_copy() -> PackedByteArray:
	var bytes := PackedByteArray()
	if not adapter_is_constructed():
		return bytes
	bytes.resize(4)
	bytes.encode_float(0, _value)
	return bytes


func _canonical_bits() -> PackedByteArray:
	if is_nan(_value):
		return "0000c07f".hex_decode()
	return adapter_payload_bytes_copy()


func java_invoke_equals__java_lang_Object(_args: Array = []) -> Variant:
	if not adapter_is_constructed():
		return Failure.new("unconstructed_reference", "java.lang.Float.equals(java.lang.Object)")
	if _args.size() != 1:
		return Failure.new("unsupported_argument_arity", "java.lang.Float.equals(java.lang.Object)")
	var obj: Variant = _args[0]
	if obj != null:
		if typeof(obj) != TYPE_OBJECT:
			return Failure.new("unsupported_reference_argument", "java.lang.Float.equals(java.lang.Object)")
		var dispatch: Script = load("res://src/runtime/JavaEqualsDispatch.gd")
		var cohort: Script = load("res://src/generated/value_dispatch/JavaEqualsCohort.gd")
		if not dispatch._admitted(obj, cohort.ENTRIES):
			return Failure.new("unsupported_reference_argument", "java.lang.Float.equals(java.lang.Object)")
	if obj == null or obj.get_script() != load(RESOURCE):
		return Completion.normal_value(false)
	return Completion.normal_value(_canonical_bits() == obj._canonical_bits())
