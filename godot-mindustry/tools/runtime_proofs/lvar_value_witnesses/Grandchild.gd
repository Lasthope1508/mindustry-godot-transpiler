# Proof-only immediate lexical super witness.
extends "res://tools/runtime_proofs/lvar_value_witnesses/Parent.gd"


func java_invoke_num__(_args: Array = []) -> Variant:
	events.append("grandchild_before")
	var result: Variant = super.java_invoke_num__(_args)
	if result is Failure or result.kind == Completion.Kind.THROW:
		return result
	events.append("grandchild_after")
	return Completion.normal_value(result.payload * 2.0)
