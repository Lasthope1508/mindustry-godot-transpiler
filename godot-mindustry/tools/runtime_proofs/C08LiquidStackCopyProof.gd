extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- LiquidStack.copy() (N2585):
	# LiquidStack.copy() (LiquidStack.java:29-31):
	#     public LiquidStack copy(){
	#         return new LiquidStack(liquid, amount);
	#     }
	# A pure function that builds a NEW stack from the
	# same liquid and amount -- in the data frame, a
	# fresh top-level Dictionary {"liquid": <name>,
	# "amount": <float>} built from the input stack's
	# two fields (the N2457/N2498 Dictionary model).
	# The liquid and amount are values, not
	# references, so the fresh Dictionary is a full
	# copy in observable terms (the shared Liquid
	# reference of Java `new LiquidStack(liquid,
	# amount)` is unobservable: content is unique by
	# name). The proof drives the function with
	# synthetic frames (no live game state) and pins
	# every branch. The equality key runs before the
	# mutation keys below, so the copy it compares is
	# still pristine.
	# TRAP (float, not int): Dictionary equality in
	# Godot 4 is type-strict -- the amount is a real
	# float, not an int.

	# A water stack copies both fields.
	var stack: Dictionary = {"liquid": "water", "amount": 2.5}
	var copied: Dictionary = registry_state.source_liquid_stack_copy_state(stack).get("copy")
	proof["copy_carries_both_fields"] = copied.size() == 2 and copied.get("liquid") == "water" and copied.get("amount") == 2.5

	# Amount 0.0 copies as a real float 0.0.
	var zero_stack: Dictionary = {"liquid": "slag", "amount": 0.0}
	var zero_copied: Dictionary = registry_state.source_liquid_stack_copy_state(zero_stack).get("copy")
	proof["copy_amount_zero_is_float"] = zero_copied.get("amount") == 0.0 and typeof(zero_copied.get("amount")) == TYPE_FLOAT

	# The liquid is a real String and the amount a real
	# float in all cases (Dictionary equality is
	# type-strict).
	proof["copy_liquid_is_string_amount_is_float"] = typeof(copied.get("liquid")) == TYPE_STRING and typeof(copied.get("amount")) == TYPE_FLOAT and typeof(zero_copied.get("liquid")) == TYPE_STRING and typeof(zero_copied.get("amount")) == TYPE_FLOAT

	# The copy equals the original per N2585 equals
	# (same liquid name, same amount).
	proof["copy_equals_original"] = registry_state.source_liquid_stack_equals_state(stack, copied).get("equals") == true

	# The result carries exactly the one envelope key.
	var one_key_result: Dictionary = registry_state.source_liquid_stack_copy_state(stack)
	proof["copy_returns_one_key_envelope"] = one_key_result.size() == 1 and one_key_result.has("copy")

	# Repeated calls with the same input agree.
	var again: Dictionary = registry_state.source_liquid_stack_copy_state(stack).get("copy")
	proof["copy_stateless_across_calls"] = again == copied

	# TRAP: the copy is a FRESH top-level Dictionary --
	# writing a top-level field through it must not
	# touch the original.
	var top_copy: Dictionary = registry_state.source_liquid_stack_copy_state(stack).get("copy")
	top_copy["amount"] = 9.5
	top_copy["liquid"] = "slag"
	proof["copy_top_level_independent"] = stack["amount"] == 2.5 and stack["liquid"] == "water"

	# TRAP: two calls return TWO independent
	# dictionaries -- writing through the first must
	# not touch the second.
	var first_call: Dictionary = registry_state.source_liquid_stack_copy_state(stack).get("copy")
	var second_call: Dictionary = registry_state.source_liquid_stack_copy_state(stack).get("copy")
	first_call["amount"] = 7.5
	proof["copy_two_calls_independent"] = second_call["amount"] == 2.5 and second_call["liquid"] == "water"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LiquidStackCopyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
