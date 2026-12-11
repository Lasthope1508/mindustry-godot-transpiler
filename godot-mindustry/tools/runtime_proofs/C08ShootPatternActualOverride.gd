# A Java-shaped old two-argument override selected through inherited three-arg.
extends "res://src/generated/classes/mindustry/entities/pattern/ShootPattern.gd"

const Completion = preload("res://src/runtime/JavaCompletion.gd")
var calls: int = 0
var seen_args: Array = []
var result: Object = Completion.normal_void()

func java_invoke_shoot__int_BulletHandler(_args: Array = []) -> Variant:
	calls += 1
	seen_args = _args.duplicate()
	return result
