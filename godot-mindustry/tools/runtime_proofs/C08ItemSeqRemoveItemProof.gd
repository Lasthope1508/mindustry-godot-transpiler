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

	# --- ItemSeq.remove(Item) (N2677):
	# core/src/mindustry/type/ItemSeq.java:135-137
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	proof["item_seq_remove_item_basic_decrement"] = _state_eq(state.source_item_seq_remove_item_state([3, 0], 3, 0), [2, 0], 2)
	proof["item_seq_remove_item_zero_goes_negative"] = _state_eq(state.source_item_seq_remove_item_state([0, 2], 2, 0), [-1, 2], 1)
	proof["item_seq_remove_item_negative_goes_lower"] = _state_eq(state.source_item_seq_remove_item_state([-2, 0], -2, 0), [-3, 0], -3)
	proof["item_seq_remove_item_only_one_removed"] = _state_eq(state.source_item_seq_remove_item_state([10, 10], 20, 1), [10, 9], 19)
	proof["item_seq_remove_item_other_slots_untouched"] = _state_eq(state.source_item_seq_remove_item_state([1, 2, 3], 6, 2), [1, 2, 2], 5)
	var tracked: Dictionary = state.source_item_seq_remove_item_state([2, 0, 1], 3, 2)
	proof["item_seq_remove_item_total_tracks"] = tracked.get("total") == 2 and _arr_sum(tracked.get("values")) == 2
	var input_values: Array = [4, 4]
	state.source_item_seq_remove_item_state(input_values, 8, 0)
	proof["item_seq_remove_item_input_not_mutated"] = input_values == [4, 4]
	var first: Dictionary = state.source_item_seq_remove_item_state([1, 1], 2, 0)
	first.get("values")[0] = 99
	proof["item_seq_remove_item_result_independent"] = _state_eq(state.source_item_seq_remove_item_state([1, 1], 2, 0), [0, 1], 1)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemSeqRemoveItemProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
