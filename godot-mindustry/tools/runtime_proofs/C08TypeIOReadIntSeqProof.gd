extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readIntSeq(Reads) (N2653):
	# TypeIO.java:1063-1071:
	# public static IntSeq readIntSeq(Reads read){
	# int size = read.i();
	# IntSeq result = new IntSeq(size);
	# for(int i = 0; i < size; i++){
	# result.items[i] = read.i();
	# }
	# result.size = size;
	# return result;
	# }
	# Frame: the GD function receives the
	# already-read int size and the fully
	# decoded int array the Reads stream
	# would have produced, already read;
	# the result carries both size and
	# items because an IntSeq IS size +
	# items.

	var items: Array = [7, -3, 42]
	var result: Dictionary = state.source_type_io_read_int_seq_state(3, items)
	proof["int_seq_value_is_array"] = result.get("items") == items
	proof["int_seq_empty_is_empty"] = state.source_type_io_read_int_seq_state(0, []).get("items") == [] and state.source_type_io_read_int_seq_state(0, []).get("size") == 0
	proof["int_seq_has_size_and_items"] = result.get("size") == 3 and result.get("items") == items
	proof["int_seq_returns_two_key_envelope"] = result.size() == 2 and result.has("size") and result.has("items")
	proof["int_seq_result_has_items_key"] = result.has("items")
	var again: Dictionary = state.source_type_io_read_int_seq_state(3, items)
	proof["int_seq_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_int_seq_state(3, items)
	proof["int_seq_stateless_across_calls"] = third == result
	proof["int_seq_size_matches_items"] = result.get("size") == result.get("items").size()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadIntSeqProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
