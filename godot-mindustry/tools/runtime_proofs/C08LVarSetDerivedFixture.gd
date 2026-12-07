# Test-only source dispatch traps, not production receiver fields.
extends "res://src/generated/classes/mindustry/logic/LVar.gd"

var calls: Array = []

func java_method_setnum_11(_args: Array = []) -> void:
	calls.append("setnum")

func java_method_setobj_12(_args: Array = []) -> void:
	calls.append("setobj")

func java_method_num_4(_args: Array = []) -> float:
	calls.append("num")
	return 99.0

func java_method_obj_1(_args: Array = []) -> Variant:
	calls.append("obj")
	return null

static func java_method_invalid_15(_args: Array = []) -> bool:
	return false
