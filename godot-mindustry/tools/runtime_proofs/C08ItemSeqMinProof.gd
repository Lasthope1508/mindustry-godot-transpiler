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

	# --- ItemSeq.min(int) (N2677):
	# core/src/mindustry/type/ItemSeq.java:73-77
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	proof["item_seq_min_caps_above"] = _state_eq(state.source_item_seq_min_state([10, 3, 7], 20, [0, 1, 2], 5), [5, 3, 5], 13)
	proof["item_seq_min_below_cap_untouched"] = _state_eq(state.source_item_seq_min_state([1, 2], 3, [0, 1], 9), [1, 2], 3)
	proof["item_seq_min_exact_cap_untouched"] = _state_eq(state.source_item_seq_min_state([5, 5], 10, [0, 1], 5), [5, 5], 10)
	var capped: Dictionary = state.source_item_seq_min_state([8, 8], 16, [0, 1], 3)
	proof["item_seq_min_total_adjusted"] = capped.get("total") == 6 and _arr_sum(capped.get("values")) == 6
	proof["item_seq_min_negative_number_sets_negative"] = _state_eq(state.source_item_seq_min_state([5, 5], 10, [0, 1], -2), [-2, -2], -4)
	proof["item_seq_min_unlisted_item_untouched"] = _state_eq(state.source_item_seq_min_state([10, 10], 20, [0], 4), [4, 10], 14)
	var input_values: Array = [9, 9]
	state.source_item_seq_min_state(input_values, 18, [0, 1], 1)
	proof["item_seq_min_input_not_mutated"] = input_values == [9, 9]
	proof["item_seq_min_empty_items_noop"] = _state_eq(state.source_item_seq_min_state([4, 4], 8, [], 1), [4, 4], 8)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemSeqMinProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
