# Witness that the source four-argument callback itself remains virtual.
extends "res://src/generated/classes/mindustry/entities/pattern/ShootPattern/BulletHandler.gd"

const Completion = preload("res://src/runtime/JavaCompletion.gd")
const NPE = preload("res://src/runtime/java_lang/NullPointerException.gd")
var calls4: int = 0
var calls5: int = 0
var throws: bool = false
var throwable: Object = NPE.new()
var last_completion: Object

func java_invoke_shoot__float_float_float_float(_args: Array = []) -> Variant:
	calls4 += 1
	last_completion = Completion.throwing(throwable) if throws else Completion.normal_void()
	return last_completion

func java_invoke_shoot__float_float_float_float_Mover(_args: Array = []) -> Variant:
	calls5 += 1
	return Completion.normal_void()
