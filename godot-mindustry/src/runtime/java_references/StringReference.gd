# Selected OpenJDK17 String(char[]) construction/toCharArray/equals; zero Mindustry credit.
# Exact UTF-16 code units are retained; native Godot String is never semantic storage.
extends RefCounted

const Completion = preload("res://src/runtime/JavaCompletion.gd")
const Failure = preload("res://src/runtime/JavaInfrastructureFailure.gd")
const RESOURCE := "res://src/runtime/java_references/StringReference.gd"
const JAVA_QUALIFIED_NAME := "java.lang.String"
const JAVA_SOURCE_SUPERCLASS := "java.lang.Object"
const SOURCE_SHA256 := "06b3373be9643b9711acb19845164b30b00f3558f8f2775b685b634d755f25bd"
const CONSTRUCTOR := "java.lang.String.<init>(char[])"

var _constructed: bool = false
var _units: Array = []
var _payload := PackedByteArray()
var _coder: int = 0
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
	if typeof(args) != TYPE_ARRAY or args.size() != 1 or typeof(args[0]) != TYPE_ARRAY:
		return Failure.new("unsupported_constructor_arguments", str(descriptor))
	var source_units: Array = args[0]
	var copied: Array = []
	var compact := true
	for unit in source_units:
		if typeof(unit) != TYPE_INT or unit < 0 or unit > 65535:
			return Failure.new("unsupported_utf16_code_unit", str(descriptor))
		copied.append(unit)
		if unit > 255:
			compact = false
	_units = copied
	_coder = 0 if compact else 1
	_payload = PackedByteArray()
	if _coder == 0:
		for unit in _units:
			_payload.append(unit)
	else:
		for unit in _units:
			_payload.append(unit & 255)
			_payload.append((unit >> 8) & 255)
	_selected_descriptor = descriptor
	_constructed = true
	return Completion.normal_void()


func adapter_is_constructed() -> bool:
	return get_script() == load(RESOURCE) and _constructed and _selected_descriptor == CONSTRUCTOR


func adapter_selected_descriptor() -> String:
	return _selected_descriptor


func adapter_coder() -> int:
	return _coder


func adapter_payload_bytes_copy() -> PackedByteArray:
	return _payload.duplicate() if adapter_is_constructed() else PackedByteArray()


func java_invoke_toCharArray__(_args: Array = []) -> Variant:
	if not adapter_is_constructed() or not _args.is_empty():
		return Failure.new("unsupported_selected_getter", "java.lang.String.toCharArray()")
	return Completion.normal_value(_units.duplicate())


func java_invoke_equals__java_lang_Object(_args: Array = []) -> Variant:
	if not adapter_is_constructed() or _args.size() != 1:
		return Failure.new("unsupported_reference_equals", "java.lang.String.equals(java.lang.Object)")
	var obj: Variant = _args[0]
	if obj != null:
		if typeof(obj) != TYPE_OBJECT:
			return Failure.new("unsupported_reference_argument", "java.lang.String.equals(java.lang.Object)")
		var dispatch: Script = load("res://src/runtime/JavaEqualsDispatch.gd")
		var cohort: Script = load("res://src/generated/value_dispatch/JavaEqualsCohort.gd")
		if not dispatch._admitted(obj, cohort.ENTRIES):
			return Failure.new("unsupported_reference_argument", "java.lang.String.equals(java.lang.Object)")
	if obj == null or obj.get_script() != load(RESOURCE):
		return Completion.normal_value(false)
	return Completion.normal_value(_coder == obj._coder and _payload == obj._payload)
