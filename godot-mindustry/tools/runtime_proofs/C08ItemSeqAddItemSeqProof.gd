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

	# --- ItemSeq.add(ItemSeq) (N2676):
	# core/src/mindustry/type/ItemSeq.java:114-116
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	proof["item_seq_add_item_seq_empty_noop"] = _state_eq(state.source_item_seq_add_item_seq_state([1, 2], 3, []), [1, 2], 3)
	proof["item_seq_add_item_seq_single_entry"] = _state_eq(state.source_item_seq_add_item_seq_state([0, 0, 0], 0, [{"item_id": 1, "amount": 4}]), [0, 4, 0], 4)
	proof["item_seq_add_item_seq_multiple_entries"] = _state_eq(state.source_item_seq_add_item_seq_state([0, 0, 0], 0, [{"item_id": 0, "amount": 1}, {"item_id": 2, "amount": 8}]), [1, 0, 8], 9)
	proof["item_seq_add_item_seq_negative_entry"] = _state_eq(state.source_item_seq_add_item_seq_state([5, 5], 10, [{"item_id": 1, "amount": -3}]), [5, 2], 7)
	proof["item_seq_add_item_seq_zero_entry_adds_nothing"] = _state_eq(state.source_item_seq_add_item_seq_state([1, 2], 3, [{"item_id": 0, "amount": 0}]), [1, 2], 3)
	proof["item_seq_add_item_seq_accumulates_existing"] = _state_eq(state.source_item_seq_add_item_seq_state([3, 3], 6, [{"item_id": 0, "amount": 3}, {"item_id": 1, "amount": 3}]), [6, 6], 12)
	var input_values: Array = [4, 4]
	state.source_item_seq_add_item_seq_state(input_values, 8, [{"item_id": 1, "amount": 9}])
	proof["item_seq_add_item_seq_input_not_mutated"] = input_values == [4, 4]
	var tracked: Dictionary = state.source_item_seq_add_item_seq_state([2, 0, 1], 3, [{"item_id": 1, "amount": 7}, {"item_id": 2, "amount": -1}])
	proof["item_seq_add_item_seq_total_tracks"] = tracked.get("total") == 9 and _arr_sum(tracked.get("values")) == 9

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemSeqAddItemSeqProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
