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


func _ready() -> void:
	var proof: Dictionary = {}


	# --- ItemSeq.clear() (N2685):
	# core/src/mindustry/type/ItemSeq.java:45-48
	var basic: Dictionary = state.source_item_seq_clear_state([3, 0, 5], 8)
	proof["item_seq_clear_basic"] = _arr_eq(basic.get("values", []), [0, 0, 0]) and int(basic.get("total", -1)) == 0
	var inconsistent: Dictionary = state.source_item_seq_clear_state([3, 5], 100)
	proof["item_seq_clear_total_zeroed"] = int(inconsistent.get("total", -1)) == 0
	var length: Dictionary = state.source_item_seq_clear_state([1, 2, 3, 4], 10)
	proof["item_seq_clear_length_preserved"] = length.get("values", []).size() == 4
	var empty: Dictionary = state.source_item_seq_clear_state([], 0)
	proof["item_seq_clear_empty"] = empty.get("values", [1]).is_empty() and int(empty.get("total", -1)) == 0
	var zero: Dictionary = state.source_item_seq_clear_state([0, 0], 0)
	proof["item_seq_clear_already_zero"] = _arr_eq(zero.get("values", []), [0, 0]) and int(zero.get("total", -1)) == 0
	var negatives: Dictionary = state.source_item_seq_clear_state([-7, -1, 2], -6)
	proof["item_seq_clear_negatives_cleared"] = _arr_eq(negatives.get("values", []), [0, 0, 0]) and int(negatives.get("total", -1)) == 0
	var input_values: Array = [4, 4]
	state.source_item_seq_clear_state(input_values, 8)
	proof["item_seq_clear_input_not_mutated"] = input_values == [4, 4]
	var first: Dictionary = state.source_item_seq_clear_state([1, 1], 2)
	first.get("values")[0] = 99
	var second: Dictionary = state.source_item_seq_clear_state([1, 1], 2)
	proof["item_seq_clear_result_independent"] = _arr_eq(second.get("values", []), [0, 0])

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemSeqClearProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
