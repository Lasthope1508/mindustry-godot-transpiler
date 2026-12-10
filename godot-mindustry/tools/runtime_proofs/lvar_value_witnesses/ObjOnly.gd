# Proof-only enrollment for obj; inherited num must not imply admission.
extends "res://tools/runtime_proofs/lvar_value_witnesses/Parent.gd"


func java_invoke_obj__(_args: Array = []) -> Variant:
	events.append("obj_only_before")
	var result: Variant = super.java_invoke_obj__(_args)
	if result is Failure or result.kind == Completion.Kind.THROW:
		return result
	events.append("obj_only_after")
	return result
