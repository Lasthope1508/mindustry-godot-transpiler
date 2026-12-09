extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readItemStacks(Reads) (N2653):
	# TypeIO.java:986-992:
	# public static ItemStack[] readItemStacks(Reads read){
	# short count = read.s();
	# ItemStack[] stacks = new ItemStack[count];
	# for(int i = 0; i < count; i++)
	# stacks[i] = readItems(read);
	# return stacks;
	# }
	# Frame: the GD function receives the
	# already-read short count and the fully
	# decoded ItemStack array the nested
	# readItems calls would have produced,
	# already read. Each entry is a
	# readItems(Reads) result dict
	# {"item", "amount"} (N2611).

	var stacks: Array = [{"item": "copper", "amount": 10}, {"item": "lead", "amount": 5}]
	var result: Dictionary = state.source_type_io_read_item_stacks_state(2, stacks)
	proof["item_stacks_value_is_array"] = result.get("stacks") == stacks
	proof["item_stacks_empty_is_empty"] = state.source_type_io_read_item_stacks_state(0, []).get("stacks") == []
	proof["item_stacks_is_array"] = typeof(result.get("stacks")) == TYPE_ARRAY
	proof["item_stacks_returns_one_key_envelope"] = result.size() == 1 and result.has("stacks")
	proof["item_stacks_result_has_stacks_key"] = result.has("stacks")
	var again: Dictionary = state.source_type_io_read_item_stacks_state(2, stacks)
	proof["item_stacks_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_item_stacks_state(2, stacks)
	proof["item_stacks_stateless_across_calls"] = third == result
	proof["item_stacks_entries_are_dicts"] = result.get("stacks")[0] is Dictionary and result.get("stacks")[0].get("item") == "copper" and result.get("stacks")[0].get("amount") == 10 and result.get("stacks")[1].get("item") == "lead"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadItemStacksProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
