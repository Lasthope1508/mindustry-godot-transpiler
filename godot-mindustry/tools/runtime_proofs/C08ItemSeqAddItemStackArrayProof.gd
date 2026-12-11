extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _arr_eq(actual: Array, expected: Array) -> bool:
	if actual.size() != expected.size():
		return false
	for i in range(actual.size()):
		if int(actual[i]) != int(expected[i]):
			return false
	return true


func _arr_sum(values: Array) -> int:
	var sum := 0
	for value in values:
		sum += int(value)
	return sum


func _state_eq(result: Dictionary, expected_values: Array, expected_total: int) -> bool:
	return _arr_eq(result.get("values", []), expected_values) and int(result.get("total", -999999)) == expected_total


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ItemSeq.add(ItemStack[]) (N2676):
	# core/src/mindustry/type/ItemSeq.java:108-112
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	proof["item_seq_add_item_stack_array_empty_noop"] = _state_eq(state.source_item_seq_add_item_stack_array_state([1, 2], 3, []), [1, 2], 3)
	proof["item_seq_add_item_stack_array_single_stack"] = _state_eq(state.source_item_seq_add_item_stack_array_state([0, 0, 0], 0, [{"item_id": 2, "amount": 6}]), [0, 0, 6], 6)
	proof["item_seq_add_item_stack_array_multiple_stacks"] = _state_eq(state.source_item_seq_add_item_stack_array_state([1, 0, 0], 1, [{"item_id": 0, "amount": 2}, {"item_id": 1, "amount": 3}, {"item_id": 2, "amount": 4}]), [3, 3, 4], 10)
	proof["item_seq_add_item_stack_array_duplicate_item_accumulates"] = _state_eq(state.source_item_seq_add_item_stack_array_state([0, 0], 0, [{"item_id": 1, "amount": 2}, {"item_id": 1, "amount": 5}]), [0, 7], 7)
	proof["item_seq_add_item_stack_array_negative_amount"] = _state_eq(state.source_item_seq_add_item_stack_array_state([5, 5], 10, [{"item_id": 0, "amount": -2}, {"item_id": 1, "amount": 1}]), [3, 6], 9)
	proof["item_seq_add_item_stack_array_zero_amount"] = _state_eq(state.source_item_seq_add_item_stack_array_state([1, 2], 3, [{"item_id": 0, "amount": 0}]), [1, 2], 3)
	var input_values: Array = [4, 4]
	state.source_item_seq_add_item_stack_array_state(input_values, 8, [{"item_id": 0, "amount": 9}])
	proof["item_seq_add_item_stack_array_input_not_mutated"] = input_values == [4, 4]
	var summed: Dictionary = state.source_item_seq_add_item_stack_array_state([2, 0, 1], 3, [{"item_id": 1, "amount": 7}, {"item_id": 2, "amount": -1}])
	proof["item_seq_add_item_stack_array_total_is_sum"] = summed.get("total") == 9 and _arr_sum(summed.get("values")) == 9

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemSeqAddItemStackArrayProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
