extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_save_file_reader_custom_chunk_read_state(10, false, "")
	proof["delegates_read"] = r.get("ops") == [["read_stream"]]
	proof["length_ignored_zero"] = state.source_save_file_reader_custom_chunk_read_state(0, false, "").get("ops") == [["read_stream"]]
	proof["length_ignored_negative"] = state.source_save_file_reader_custom_chunk_read_state(-5, false, "").get("ops") == [["read_stream"]]
	proof["length_ignored_huge"] = state.source_save_file_reader_custom_chunk_read_state(999999, false, "").get("ops") == [["read_stream"]]
	proof["throw_propagates"] = state.source_save_file_reader_custom_chunk_read_state(10, true, "boom").get("thrown") == true
	proof["error_text"] = state.source_save_file_reader_custom_chunk_read_state(10, true, "boom").get("error") == "boom"
	proof["ops_single"] = r.get("ops").size() == 1
	proof["completed_flag"] = r.get("completed") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveFileReaderCustomChunkReadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
