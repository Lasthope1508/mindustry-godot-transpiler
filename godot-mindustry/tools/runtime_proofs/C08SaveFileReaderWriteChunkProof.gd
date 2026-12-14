extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var outer: Dictionary = state.source_save_file_reader_write_chunk_state(false, false, "", 7)
	proof["outer_buffer"] = outer.get("buffer") == "byte_output"
	proof["outer_writes"] = outer.get("writes") == "writes1"
	var nested: Dictionary = state.source_save_file_reader_write_chunk_state(true, false, "", 7)
	proof["nested_buffer"] = nested.get("buffer") == "byte_output2"
	proof["nested_writes"] = nested.get("writes") == "writes2"
	proof["write_int_length"] = outer.get("ops")[3] == ["write_int", 7]
	proof["write_bytes_range"] = outer.get("ops")[4] == ["write_bytes", "byte_output", 0, 7]
	proof["finally_restores"] = outer.get("chunk_nested") == false and nested.get("chunk_nested") == true and outer.get("ops")[5] == ["set_chunk_nested", false]
	var thr: Dictionary = state.source_save_file_reader_write_chunk_state(true, true, "boom", 7)
	proof["throw_skips_write_and_restores"] = thr.get("ops").size() == 4 and thr.get("chunk_nested") == true and thr.get("error") == "boom" and thr.get("thrown") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveFileReaderWriteChunkProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
