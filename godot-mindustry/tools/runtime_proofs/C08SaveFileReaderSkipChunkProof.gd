extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var ok: Dictionary = state.source_save_file_reader_skip_chunk_state(10, 10)
	proof["read_chunk_first"] = ok.get("ops")[0] == ["read_chunk", 10]
	proof["skip_second"] = ok.get("ops")[1] == ["skip_bytes", 10]
	proof["ok_no_error"] = ok.get("error") == "" and ok.get("thrown") == false
	var bad: Dictionary = state.source_save_file_reader_skip_chunk_state(10, 4)
	proof["mismatch_error_exact"] = bad.get("error") == "Could not skip bytes. Expected length: 10; Actual length: 4"
	proof["mismatch_thrown"] = bad.get("thrown") == true and bad.get("skipped") == 4
	proof["zero_length_ok"] = state.source_save_file_reader_skip_chunk_state(0, 0).get("error") == ""
	proof["negative_mismatch"] = state.source_save_file_reader_skip_chunk_state(-3, 0).get("thrown") == true
	proof["independent_calls"] = state.source_save_file_reader_skip_chunk_state(2, 2).get("ops").size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveFileReaderSkipChunkProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
