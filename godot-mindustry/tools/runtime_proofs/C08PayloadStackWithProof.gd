extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- PayloadStack.with(Object...) (N2625):
	# PayloadStack.with(Object...)
	# (PayloadStack.java:23-29):
	#     public static PayloadStack[] with(Object... items){
	#         var stacks = new PayloadStack[items.length / 2];
	#         for(int i = 0; i < items.length; i += 2){
	#             stacks[i / 2] = new PayloadStack((UnlockableContent)items[i], ((Number)items[i + 1]).intValue());
	#         }
	#         return stacks;
	#     }
	# The varargs arrive precomputed as a flat Array
	# [name, amount, ...] and come out as an Array of
	# fresh stack Dictionaries {"item": <name>,
	# "amount": <int>} (the N2457/N2498 Dictionary
	# model: the item is an UnlockableContent name).
	# The proof drives the function with synthetic
	# frames (no live game state) and pins every
	# branch.
	# TRAP (int, not float): Dictionary equality in
	# Godot 4 is type-strict -- every amount is a
	# real int (Number.intValue truncates toward
	# zero, like GD int()).

	# Flat pairs build stacks in order.
	var pairs: Array = ["router", 4, "conveyor", 2]
	var stacks: Array = registry_state.source_payload_stack_with_state(pairs).get("stacks")
	proof["with_builds_stacks"] = stacks.size() == 2 and stacks[0].get("item") == "router" and stacks[0].get("amount") == 4 and stacks[1].get("item") == "conveyor" and stacks[1].get("amount") == 2

	# A single pair builds a single stack.
	var single: Array = registry_state.source_payload_stack_with_state(["router", 1]).get("stacks")
	proof["with_single_pair"] = single.size() == 1 and single[0].get("item") == "router" and single[0].get("amount") == 1

	# Empty pairs build an empty array.
	var empty: Array = registry_state.source_payload_stack_with_state([]).get("stacks")
	proof["with_empty_pairs"] = empty.is_empty()

	# The pair order is preserved in the output.
	proof["with_preserves_order"] = stacks[0].get("item") == "router" and stacks[1].get("item") == "conveyor"

	# Every amount is a real int (Dictionary equality
	# is type-strict).
	proof["with_amounts_are_int"] = typeof(stacks[0].get("amount")) == TYPE_INT and typeof(stacks[1].get("amount")) == TYPE_INT and typeof(single[0].get("amount")) == TYPE_INT

	# A float amount in the pairs is truncated toward
	# zero by int(), like Java Number.intValue().
	var truncated: Array = registry_state.source_payload_stack_with_state(["router", 2.9]).get("stacks")
	proof["with_truncates_float_amounts"] = truncated.size() == 1 and truncated[0].get("amount") == 2

	# The result carries exactly the one envelope key.
	var one_key_result: Dictionary = registry_state.source_payload_stack_with_state(pairs)
	proof["with_returns_one_key_envelope"] = one_key_result.size() == 1 and one_key_result.has("stacks")

	# Repeated calls with the same input agree.
	var again: Array = registry_state.source_payload_stack_with_state(pairs).get("stacks")
	proof["with_stateless_across_calls"] = again == stacks

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PayloadStackWithProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
