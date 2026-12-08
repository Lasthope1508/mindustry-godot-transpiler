extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- LiquidStack.set(Liquid, float) (N2625):
	# LiquidStack.set(Liquid, float)
	# (LiquidStack.java:23-27):
	#     public LiquidStack set(Liquid liquid, float amount){
	#         this.liquid = liquid;
	#         this.amount = amount;
	#         return this;
	#     }
	# Java MUTATES the receiver and returns this; GD
	# returns a NEW top-level Dictionary {"liquid":
	# <name>, "amount": <float>} built from the two
	# precomputed inputs (the N2457/N2498 Dictionary
	# model). The mutation is unobservable in the
	# value frame (the C8-25 G5 decision), so set
	# takes no stack input at all. The proof drives
	# the function with synthetic frames (no live game
	# state) and pins every branch.
	# TRAP (float, not int): Dictionary equality in
	# Godot 4 is type-strict -- the amount is a real
	# float.

	# A set builds the stack from both inputs.
	var stack: Dictionary = registry_state.source_liquid_stack_set_state("water", 2.5).get("stack")
	proof["set_builds_stack"] = stack.get("liquid") == "water" and is_equal_approx(float(stack.get("amount")), 2.5)

	# Both fields are replaced at once: a second
	# call with different inputs replaces both.
	var other: Dictionary = registry_state.source_liquid_stack_set_state("oil", 0.5).get("stack")
	proof["set_replaces_both_fields"] = other.get("liquid") == "oil" and is_equal_approx(float(other.get("amount")), 0.5) and other.get("liquid") != stack.get("liquid")

	# The amount is a real float (Dictionary equality
	# is type-strict).
	proof["set_amount_is_float"] = typeof(stack.get("amount")) == TYPE_FLOAT and typeof(other.get("amount")) == TYPE_FLOAT

	# A zero amount is a real float zero, not an int.
	var zero: Dictionary = registry_state.source_liquid_stack_set_state("water", 0.0).get("stack")
	proof["set_zero_amount"] = is_equal_approx(float(zero.get("amount")), 0.0) and typeof(zero.get("amount")) == TYPE_FLOAT

	# A negative amount is preserved, never clamped.
	var negative: Dictionary = registry_state.source_liquid_stack_set_state("water", -1.5).get("stack")
	proof["set_negative_amount"] = is_equal_approx(float(negative.get("amount")), -1.5)

	# The result carries exactly the one envelope key.
	var one_key_result: Dictionary = registry_state.source_liquid_stack_set_state("water", 2.5)
	proof["set_returns_one_key_envelope"] = one_key_result.size() == 1 and one_key_result.has("stack")

	# Each call builds a fresh Dictionary: mutating
	# one result never leaks into the next call.
	var first: Dictionary = registry_state.source_liquid_stack_set_state("water", 1.0).get("stack")
	first["amount"] = 99.0
	var second: Dictionary = registry_state.source_liquid_stack_set_state("water", 1.0).get("stack")
	proof["set_stack_is_fresh_dictionary"] = is_equal_approx(float(second.get("amount")), 1.0)

	# Repeated calls with the same input agree.
	var again: Dictionary = registry_state.source_liquid_stack_set_state("water", 2.5).get("stack")
	proof["set_stateless_across_calls"] = again == stack

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LiquidStackSetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
