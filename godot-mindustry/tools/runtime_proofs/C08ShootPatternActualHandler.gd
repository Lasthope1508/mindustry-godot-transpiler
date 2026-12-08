# Test witness for actual source callbacks; not a gameplay implementation.
extends "res://src/generated/classes/mindustry/entities/pattern/ShootPattern/BulletHandler.gd"

const Completion = preload("res://src/runtime/JavaCompletion.gd")
const NPE = preload("res://src/runtime/java_lang/NullPointerException.gd")
var target: Object
var calls: int = 0
var events: Array = []
var mode: String = "normal"
var seen_receiver_id: int = 0
var throwable: Object = NPE.new()
var last_completion: Object

func java_invoke_shoot__float_float_float_float_Mover(_args: Array = []) -> Variant:
	calls += 1
	seen_receiver_id = get_instance_id()
	events.append(_args.duplicate())
	if calls == 1:
		if mode == "shrink":
			target.shots = 1
		elif mode == "grow":
			target.shots = 3
		elif mode == "delays":
			target.firstShotDelay = 10.0
			target.shotDelay = 2.0
	last_completion = Completion.throwing(throwable) if mode == "throw" else Completion.normal_void()
	return last_completion
