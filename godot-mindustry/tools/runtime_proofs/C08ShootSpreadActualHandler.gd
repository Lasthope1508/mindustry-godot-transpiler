# Callback witness for a live mutation of the source subclass field.
extends "res://tools/runtime_proofs/C08ShootPatternActualHandler.gd"

func java_invoke_shoot__float_float_float_float_Mover(_args: Array = []) -> Variant:
	var result = super.java_invoke_shoot__float_float_float_float_Mover(_args)
	if calls == 1 and mode == "spread":
		target.spread = 10.0
	return result
