# Proof-only canonical override; not a production Java class.
extends "res://src/generated/classes/mindustry/logic/LVar.gd"

const Completion = preload("res://src/runtime/JavaCompletion.gd")
const Failure = preload("res://src/runtime/JavaInfrastructureFailure.gd")
const NPE = preload("res://src/runtime/java_lang/NullPointerException.gd")
var events: Array = []
var parent_throw := false
var throwable := NPE.new()
var emitted: Variant
var observed_receiver: WeakRef


func java_invoke_num__(_args: Array = []) -> Variant:
	observed_receiver = weakref(self)
	events.append("parent_before")
	if parent_throw:
		emitted = Completion.throwing(throwable)
		return emitted
	var result: Variant = super.java_invoke_num__(_args)
	if result is Failure or result.kind == Completion.Kind.THROW:
		return result
	events.append("parent_after")
	return Completion.normal_value(result.payload + 10.0)


func java_invoke_obj__(_args: Array = []) -> Variant:
	observed_receiver = weakref(self)
	events.append("obj_before")
	var result: Variant = super.java_invoke_obj__(_args)
	if result is Failure or result.kind == Completion.Kind.THROW:
		return result
	events.append("obj_after")
	return result
