# Handwritten compatibility transport for generated Java control flow.
# Not a Mindustry method implementation; earns no source-method credit.
# Generated callers must inspect kind before executing their next source statement.
# Native Godot errors are NOT translated into source THROW by this carrier.
extends RefCounted
class_name JavaCompletion

enum Kind { NORMAL_VALUE, NORMAL_VOID, THROW }

var _kind: Kind
var _payload: Variant

var kind: Kind:
	get:
		return _kind

var payload: Variant:
	get:
		return _payload


func _init(completion_kind: Kind, completion_payload: Variant) -> void:
	_kind = completion_kind
	_payload = completion_payload


static func normal_value(value: Variant) -> JavaCompletion:
	return new(Kind.NORMAL_VALUE, value)


static func normal_void() -> JavaCompletion:
	return new(Kind.NORMAL_VOID, null)


# Precondition: a participating source operation supplies its non-null Throwable.
# The carrier neither manufactures a Java class identity nor catches host faults.
static func throwing(throwable: Object) -> JavaCompletion:
	return new(Kind.THROW, throwable)
