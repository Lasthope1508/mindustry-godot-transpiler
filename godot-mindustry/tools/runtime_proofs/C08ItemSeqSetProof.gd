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

	# --- ItemSeq.set(Item, int) (N2677):
	# core/src/mindustry/type/ItemSeq.java:100-102
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	proof["item_seq_set_basic_from_zero"] = _state_eq(state.source_item_seq_set_state([0, 0, 0], 0, 1, 5), [0, 5, 0], 5)
	proof["item_seq_set_higher"] = _state_eq(state.source_item_seq_set_state([3, 0], 3, 0, 9), [9, 0], 9)
	proof["item_seq_set_lower_decreases_total"] = _state_eq(state.source_item_seq_set_state([10, 5], 15, 0, 4), [4, 5], 9)
	proof["item_seq_set_same_noop"] = _state_eq(state.source_item_seq_set_state([6, 1], 7, 0, 6), [6, 1], 7)
	proof["item_seq_set_negative"] = _state_eq(state.source_item_seq_set_state([2, 2], 4, 1, -3), [2, -3], -1)
	proof["item_seq_set_other_slots_untouched"] = _state_eq(state.source_item_seq_set_state([1, 2, 3], 6, 2, 0), [1, 2, 0], 3)
	var input_values: Array = [4, 4]
	state.source_item_seq_set_state(input_values, 8, 0, 1)
	proof["item_seq_set_input_not_mutated"] = input_values == [4, 4]
	var first: Dictionary = state.source_item_seq_set_state([1, 1], 2, 0, 8)
	first.get("values")[0] = 99
	proof["item_seq_set_result_independent"] = _state_eq(state.source_item_seq_set_state([1, 1], 2, 0, 8), [8, 1], 9)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemSeqSetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
