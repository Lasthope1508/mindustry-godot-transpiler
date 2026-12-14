# Test-only equivalent of a Java LVar.set override; fields are not production state.
extends "res://src/generated/classes/mindustry/logic/LVar.gd"

const Completion = preload("res://src/runtime/JavaCompletion.gd")
const NPE = preload("res://src/runtime/java_lang/NullPointerException.gd")
var calls: int = 0
var source_seen: Object
var throws: bool = false
var throwable: Object = NPE.new()
var completion: Object

func java_method_set_14(_args: Array = []) -> Variant:
	calls += 1
	source_seen = _args[0]
	numval = 41.0
	completion = Completion.throwing(throwable) if throws else Completion.normal_void()
	return completion
