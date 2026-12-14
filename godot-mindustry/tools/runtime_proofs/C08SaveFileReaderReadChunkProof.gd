extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var ok: Dictionary = state.source_save_file_reader_read_chunk_state(42, false, "")
	proof["read_int_first"] = ok.get("ops")[0] == ["read_int", 42]
	proof["runner_second"] = ok.get("ops")[1] == ["runner_accept", 42]
	proof["length_returned"] = ok.get("length") == 42
	proof["negative_length"] = state.source_save_file_reader_read_chunk_state(-5, false, "").get("length") == -5
	var thr: Dictionary = state.source_save_file_reader_read_chunk_state(42, true, "boom")
	proof["throw_error"] = thr.get("error") == "boom"
	proof["throw_flag"] = thr.get("thrown") == true and thr.get("length") == 42
	proof["ok_no_error"] = ok.get("error") == "" and ok.get("thrown") == false
	proof["independent_calls"] = state.source_save_file_reader_read_chunk_state(1, false, "").get("ops").size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveFileReaderReadChunkProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
