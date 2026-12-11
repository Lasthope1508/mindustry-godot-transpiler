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

	# --- ItemSeq.add(Item) (N2676):
	# core/src/mindustry/type/ItemSeq.java:122-124
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	proof["item_seq_add_item_adds_one"] = _state_eq(state.source_item_seq_add_item_state([0, 0, 0], 0, 1), [0, 1, 0], 1)
	proof["item_seq_add_item_accumulates_existing"] = _state_eq(state.source_item_seq_add_item_state([3, 0], 3, 0), [4, 0], 4)
	proof["item_seq_add_item_from_zero_total"] = _state_eq(state.source_item_seq_add_item_state([0, 0], 0, 0), [1, 0], 1)
	proof["item_seq_add_item_other_slots_untouched"] = _state_eq(state.source_item_seq_add_item_state([1, 2, 3], 6, 2), [1, 2, 4], 7)
	var once: Dictionary = state.source_item_seq_add_item_state([0, 0], 0, 1)
	proof["item_seq_add_item_twice_via_threading"] = _state_eq(state.source_item_seq_add_item_state(once.get("values"), once.get("total"), 1), [0, 2], 2)
	var input_values: Array = [4, 4]
	state.source_item_seq_add_item_state(input_values, 8, 0)
	proof["item_seq_add_item_input_not_mutated"] = input_values == [4, 4]
	proof["item_seq_add_item_last_slot"] = _state_eq(state.source_item_seq_add_item_state([0, 0, 0, 0], 0, 3), [0, 0, 0, 1], 1)
	var bumped: Dictionary = state.source_item_seq_add_item_state([40, 1], 41, 1)
	proof["item_seq_add_item_total_increments_by_one"] = bumped.get("total") == 42 and _arr_sum(bumped.get("values")) == 42

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemSeqAddItemProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
