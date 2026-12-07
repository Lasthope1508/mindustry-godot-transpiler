# Test-only concrete implementation of the source five-argument contract.
extends "res://src/generated/classes/mindustry/entities/pattern/ShootPattern/BulletHandler.gd"

const Completion = preload("res://src/runtime/JavaCompletion.gd")
const NPE = preload("res://src/runtime/java_lang/NullPointerException.gd")
var calls: int = 0
var seen_args: Array = []
var throws: bool = false
var phase: String = "fresh"
var throwable: Object = NPE.new()
var last_completion: Object

func java_invoke_shoot__float_float_float_float_Mover(_args: Array = []) -> Variant:
	calls += 1
	seen_args = _args.duplicate()
	phase = "entered"
	last_completion = Completion.throwing(throwable) if throws else Completion.normal_void()
	return last_completion
