extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ItemStack.list(Object...) (N2624):
	# ItemStack.list(Object...) (ItemStack.java:55-61):
	#     public static Seq<ItemStack> list(Object... items){
	#         Seq<ItemStack> stacks = new Seq<>(items.length / 2);
	#         for(int i = 0; i < items.length; i += 2){
	#             stacks.add(new ItemStack((Item)items[i], ((Number)items[i + 1]).intValue()));
	#         }
	#         return stacks;
	#     }
	# The GD frame does not distinguish Seq from a
	# plain array, so list has the same shape as with
	# -- the varargs arrive precomputed as a flat
	# Array [name, amount, ...] and come out as an
	# Array of fresh stack Dictionaries {"item":
	# <name>, "amount": <int>} (the N2457/N2498
	# Dictionary model). The proof drives the function
	# with synthetic frames (no live game state) and
	# pins every branch.
	# TRAP (flat pairs): the frame carries the pairs
	# flattened -- an odd-length input has no last
	# amount and is out of frame. TRAP (int, not
	# float): Dictionary equality in Godot 4 is
	# type-strict -- every amount is a real int.

	# Two pairs build two stacks.
	var pairs: Array = ["copper", 5, "lead", 3]
	var stacks: Array = registry_state.source_item_stack_list_state(pairs).get("stacks")
	proof["list_builds_pairs"] = stacks.size() == 2 and stacks[0].get("item") == "copper" and stacks[0].get("amount") == 5 and stacks[1].get("item") == "lead" and stacks[1].get("amount") == 3

	# A single pair builds a single stack.
	var single: Array = registry_state.source_item_stack_list_state(["titanium", 7]).get("stacks")
	proof["list_single_pair"] = single.size() == 1 and single[0].get("item") == "titanium" and single[0].get("amount") == 7

	# An empty input stays empty.
	var empty: Array = registry_state.source_item_stack_list_state([]).get("stacks")
	proof["list_empty_pairs"] = empty.is_empty()

	# Every amount is a real int (Dictionary equality
	# is type-strict).
	proof["list_amounts_are_int"] = typeof(stacks[0].get("amount")) == TYPE_INT and typeof(stacks[1].get("amount")) == TYPE_INT and typeof(single[0].get("amount")) == TYPE_INT

	# Every item is a real String.
	proof["list_items_are_strings"] = typeof(stacks[0].get("item")) == TYPE_STRING and typeof(stacks[1].get("item")) == TYPE_STRING and typeof(single[0].get("item")) == TYPE_STRING

	# The result carries exactly the one envelope key.
	var one_key_result: Dictionary = registry_state.source_item_stack_list_state(pairs)
	proof["list_returns_one_key_envelope"] = one_key_result.size() == 1 and one_key_result.has("stacks")

	# Repeated calls with the same input agree.
	var again: Array = registry_state.source_item_stack_list_state(pairs).get("stacks")
	proof["list_stateless_across_calls"] = again == stacks

	# The pair order is preserved.
	var ordered: Array = registry_state.source_item_stack_list_state(["copper", 1, "lead", 2, "titanium", 3]).get("stacks")
	proof["list_preserves_order"] = ordered[0].get("item") == "copper" and ordered[1].get("item") == "lead" and ordered[2].get("item") == "titanium" and ordered[0].get("amount") == 1 and ordered[1].get("amount") == 2 and ordered[2].get("amount") == 3

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemStackListProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
