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

	# --- ItemSeq.checkNegative() (N2677):
	# core/src/mindustry/type/ItemSeq.java:24-28
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	proof["item_seq_check_negative_basic_clamp"] = _state_eq(state.source_item_seq_check_negative_state([-3, 5, 0], 2), [0, 5, 0], 2)
	proof["item_seq_check_negative_multiple_negatives"] = _state_eq(state.source_item_seq_check_negative_state([-1, -2, 4, -9], -8), [0, 0, 4, 0], -8)
	proof["item_seq_check_negative_positives_untouched"] = _state_eq(state.source_item_seq_check_negative_state([1, 2, 3], 6), [1, 2, 3], 6)
	proof["item_seq_check_negative_zero_untouched"] = _state_eq(state.source_item_seq_check_negative_state([0, 0], 0), [0, 0], 0)
	var clamped: Dictionary = state.source_item_seq_check_negative_state([-5, 5], 0)
	proof["item_seq_check_negative_total_not_adjusted"] = clamped.get("total") == 0 and _arr_sum(clamped.get("values")) == 5
	proof["item_seq_check_negative_all_negative"] = _state_eq(state.source_item_seq_check_negative_state([-7, -1], -8), [0, 0], -8)
	var input_values: Array = [-4, 4]
	state.source_item_seq_check_negative_state(input_values, 0)
	proof["item_seq_check_negative_input_not_mutated"] = input_values == [-4, 4]
	var first: Dictionary = state.source_item_seq_check_negative_state([-1, 1], 0)
	first.get("values")[0] = 99
	proof["item_seq_check_negative_result_independent"] = _state_eq(state.source_item_seq_check_negative_state([-1, 1], 0), [0, 1], 0)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemSeqCheckNegativeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
