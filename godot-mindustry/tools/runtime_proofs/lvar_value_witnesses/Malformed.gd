# Proof-only admitted-but-malformed return discriminator.
extends "res://tools/runtime_proofs/lvar_value_witnesses/Parent.gd"


func java_invoke_num__(_args: Array = []) -> Variant:
	events.append("malformed_before")
	return 0.0
