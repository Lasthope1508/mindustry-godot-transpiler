extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ItemStack.copy(ItemStack[]) (N2624):
	# ItemStack.copy(ItemStack[]) (ItemStack.java:63-69):
	#     public static ItemStack[] copy(ItemStack[] stacks){
	#         var out = new ItemStack[stacks.length];
	#         for(int i = 0; i < out.length; i++){
	#             out[i] = stacks[i].copy();
	#         }
	#         return out;
	#     }
	# A NEW array of fresh stack Dictionaries, each
	# element copied through the N2585 no-arg copy
	# (Dictionary duplicate) -- in the data frame, an
	# Array of Dictionaries {"item": <name>, "amount":
	# <int>} (the N2457/N2498 Dictionary model). The
	# proof drives the function with synthetic frames
	# (no live game state) and pins every branch. The
	# independence keys run after the equality keys
	# below, so the copies they mutate are still
	# pristine when compared.
	# TRAP (delegate, not rebuild): each element goes
	# through source_item_stack_copy_state, so the copy
	# logic lives in exactly one place. TRAP (int, not
	# float): Dictionary equality in Godot 4 is
	# type-strict -- every amount is a real int.

	# The copy carries every stack.
	var stacks: Array = [{"item": "copper", "amount": 5}, {"item": "lead", "amount": 3}]
	var copied: Array = registry_state.source_item_stack_copy_array_state(stacks).get("stacks")
	proof["copy_array_carries_all_stacks"] = copied.size() == 2 and copied[0].get("item") == "copper" and copied[0].get("amount") == 5 and copied[1].get("item") == "lead" and copied[1].get("amount") == 3

	# An empty array stays empty.
	var empty: Array = registry_state.source_item_stack_copy_array_state([]).get("stacks")
	proof["copy_array_empty"] = empty.is_empty()

	# Every amount is a real int (Dictionary equality
	# is type-strict).
	proof["copy_array_amounts_are_int"] = typeof(copied[0].get("amount")) == TYPE_INT and typeof(copied[1].get("amount")) == TYPE_INT

	# The result carries exactly the one envelope key.
	var one_key_result: Dictionary = registry_state.source_item_stack_copy_array_state(stacks)
	proof["copy_array_returns_one_key_envelope"] = one_key_result.size() == 1 and one_key_result.has("stacks")

	# Repeated calls with the same input agree.
	var again: Array = registry_state.source_item_stack_copy_array_state(stacks).get("stacks")
	proof["copy_array_stateless_across_calls"] = again == copied

	# The element order is preserved.
	proof["copy_array_preserves_order"] = copied[0].get("item") == "copper" and copied[1].get("item") == "lead"

	# TRAP: the copied elements are FRESH Dictionaries
	# -- writing through one must not touch the source.
	var top_copy: Array = registry_state.source_item_stack_copy_array_state(stacks).get("stacks")
	top_copy[0]["amount"] = 99
	top_copy[0]["item"] = "titanium"
	proof["copy_array_elements_independent"] = stacks[0]["amount"] == 5 and stacks[0]["item"] == "copper" and stacks[1]["amount"] == 3

	# TRAP: two calls return TWO independent arrays --
	# writing through the first must not touch the second.
	var first_call: Array = registry_state.source_item_stack_copy_array_state(stacks).get("stacks")
	var second_call: Array = registry_state.source_item_stack_copy_array_state(stacks).get("stacks")
	first_call[0]["amount"] = 77
	proof["copy_array_two_calls_independent"] = second_call[0]["amount"] == 5 and second_call[0]["item"] == "copper"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemStackCopyArrayProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
