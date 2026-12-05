extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- LiquidStack.equals(LiquidStack) (N2585):
	# LiquidStack.equals(LiquidStack) (LiquidStack.java:33-35):
	#     public boolean equals(LiquidStack other){
	#         return other != null && other.liquid == liquid && other.amount == amount;
	#     }
	# A pure predicate: the liquid compared by identity
	# in Java, by content name in the data frame
	# (content is unique by name), and the amount by
	# plain float `==`. The type guard comes first
	# (the N2457 precedent): a null or non-Dictionary
	# other is never equal, because `==` against a
	# non-Dictionary is an invalid operation in
	# GDScript. The proof drives the function with
	# synthetic frames (no live game state) and pins
	# every branch.
	# TRAP (plain ==, NOT Float.compare): Java `==` on
	# float gives NaN != NaN and -0.0 == 0.0, and GD
	# `==` on float has exactly those semantics -- the
	# N2457 _float_compare helper (Float.compare
	# semantics: NaN == NaN, -0.0 < 0.0) is deliberately
	# NOT used here. TRAP (typed overload only):
	# equals(Object) (LiquidStack.java:67-71, with a
	# `this == o` shortcut) is a DIFFERENT method --
	# it is NOT ported here. TRAP (-0.0 by runtime
	# negation): float zero constants in one script
	# all take the sign of the file's first zero
	# constant (Godot 4.6.2), so -0.0 is made by
	# negating a runtime variable, never by a literal,
	# and the value is checked with String.num before
	# it is used.

	# Identical fields are equal, in a one-key
	# envelope.
	var base: Dictionary = {"liquid": "water", "amount": 2.5}
	var identical: Dictionary = {"liquid": "water", "amount": 2.5}
	var identical_result: Dictionary = registry_state.source_liquid_stack_equals_state(base, identical)
	proof["equals_identical_fields_true"] = identical_result.get("equals") == true and identical_result.size() == 1

	# A stack equals itself.
	proof["equals_same_dict_true"] = registry_state.source_liquid_stack_equals_state(base, base).get("equals") == true

	# Null and wrong types are never equal.
	proof["equals_null_and_wrong_type_false"] = registry_state.source_liquid_stack_equals_state(base, null).get("equals") == false and registry_state.source_liquid_stack_equals_state(base, "water").get("equals") == false and registry_state.source_liquid_stack_equals_state(base, 42).get("equals") == false and registry_state.source_liquid_stack_equals_state(base, ["water"]).get("equals") == false

	# A different liquid is not equal.
	var liquid_diff: Dictionary = {"liquid": "slag", "amount": 2.5}
	proof["equals_liquid_diff_false"] = registry_state.source_liquid_stack_equals_state(base, liquid_diff).get("equals") == false

	# A different amount is not equal.
	var amount_diff: Dictionary = {"liquid": "water", "amount": 3.5}
	proof["equals_amount_diff_false"] = registry_state.source_liquid_stack_equals_state(base, amount_diff).get("equals") == false

	# TRAP (plain ==): -0.0 equals 0.0 -- made by
	# runtime negation and checked with String.num
	# before use.
	var zero: float = 0.0
	var neg_zero: float = -zero
	proof["equals_negative_zero_amount_equal"] = String.num(neg_zero) == "-0.0" and registry_state.source_liquid_stack_equals_state({"liquid": "water", "amount": neg_zero}, {"liquid": "water", "amount": 0.0}).get("equals") == true and registry_state.source_liquid_stack_equals_state({"liquid": "water", "amount": 0.0}, {"liquid": "water", "amount": neg_zero}).get("equals") == true

	# TRAP (plain ==): NaN never equals NaN.
	var nan_val: float = 0.0 / 0.0
	proof["equals_nan_amount_not_equal"] = is_nan(nan_val) and registry_state.source_liquid_stack_equals_state({"liquid": "water", "amount": nan_val}, {"liquid": "water", "amount": nan_val}).get("equals") == false and registry_state.source_liquid_stack_equals_state(base, {"liquid": "water", "amount": nan_val}).get("equals") == false

	# The result is a one-key envelope carrying a real
	# bool (not int).
	var bool_result: Dictionary = registry_state.source_liquid_stack_equals_state(base, identical)
	proof["equals_returns_bool_one_key_envelope"] = bool_result.size() == 1 and bool_result.has("equals") and typeof(bool_result.get("equals")) == TYPE_BOOL

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LiquidStackEqualsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
