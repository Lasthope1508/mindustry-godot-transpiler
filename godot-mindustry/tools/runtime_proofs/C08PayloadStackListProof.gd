extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- PayloadStack.list(Object...) (N2625):
	# PayloadStack.list(Object...)
	# (PayloadStack.java:31-37):
	#     public static Seq<PayloadStack> list(Object... items){
	#         Seq<PayloadStack> stacks = new Seq<>(items.length / 2);
	#         for(int i = 0; i < items.length; i += 2){
	#             stacks.add(new PayloadStack((UnlockableContent)items[i], ((Number)items[i + 1]).intValue()));
	#         }
	#         return stacks;
	#     }
	# The GD frame does not distinguish Seq from a
	# plain array, so list has the same shape as
	# with -- the varargs arrive precomputed as a
	# flat Array [name, amount, ...] and come out as
	# an Array of fresh stack Dictionaries {"item":
	# <name>, "amount": <int>} (the N2457/N2498
	# Dictionary model) -- but it is a separate GD
	# function because it is a different Java method.
	# The proof drives the function with synthetic
	# frames (no live game state) and pins every
	# branch.
	# TRAP (int, not float): Dictionary equality in
	# Godot 4 is type-strict -- every amount is a
	# real int (Number.intValue truncates toward
	# zero, like GD int()).

	# Flat pairs build stacks in order.
	var pairs: Array = ["router", 4, "conveyor", 2]
	var stacks: Array = registry_state.source_payload_stack_list_state(pairs).get("stacks")
	proof["list_builds_stacks"] = stacks.size() == 2 and stacks[0].get("item") == "router" and stacks[0].get("amount") == 4 and stacks[1].get("item") == "conveyor" and stacks[1].get("amount") == 2

	# A single pair builds a single stack.
	var single: Array = registry_state.source_payload_stack_list_state(["router", 1]).get("stacks")
	proof["list_single_pair"] = single.size() == 1 and single[0].get("item") == "router" and single[0].get("amount") == 1

	# Empty pairs build an empty array.
	var empty: Array = registry_state.source_payload_stack_list_state([]).get("stacks")
	proof["list_empty_pairs"] = empty.is_empty()

	# The pair order is preserved in the output.
	proof["list_preserves_order"] = stacks[0].get("item") == "router" and stacks[1].get("item") == "conveyor"

	# Every amount is a real int (Dictionary equality
	# is type-strict).
	proof["list_amounts_are_int"] = typeof(stacks[0].get("amount")) == TYPE_INT and typeof(stacks[1].get("amount")) == TYPE_INT and typeof(single[0].get("amount")) == TYPE_INT

	# A float amount in the pairs is truncated toward
	# zero by int(), like Java Number.intValue().
	var truncated: Array = registry_state.source_payload_stack_list_state(["router", 2.9]).get("stacks")
	proof["list_truncates_float_amounts"] = truncated.size() == 1 and truncated[0].get("amount") == 2

	# The result carries exactly the one envelope key.
	var one_key_result: Dictionary = registry_state.source_payload_stack_list_state(pairs)
	proof["list_returns_one_key_envelope"] = one_key_result.size() == 1 and one_key_result.has("stacks")

	# Repeated calls with the same input agree.
	var again: Array = registry_state.source_payload_stack_list_state(pairs).get("stacks")
	proof["list_stateless_across_calls"] = again == stacks

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PayloadStackListProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
