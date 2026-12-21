extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_save_file_reader_read_chunk_reads_state(12, false, "")
	proof["happy_length"] = r.get("length") == 12
	proof["happy_ops_order"] = r.get("ops") == [["read_int", 12], ["set_chunk_reads_input"], ["runner_accept", 12]]
	proof["happy_not_thrown"] = r.get("thrown") == false and r.get("error") == ""
	var t: Dictionary = state.source_save_file_reader_read_chunk_reads_state(5, true, "boom")
	proof["runner_throw_error"] = t.get("error") == "boom"
	proof["runner_throw_thrown"] = t.get("thrown") == true and t.get("length") == 5
	proof["throw_ops_order"] = t.get("ops") == [["read_int", 5], ["set_chunk_reads_input"], ["runner_accept", 5]]
	var neg: Dictionary = state.source_save_file_reader_read_chunk_reads_state(-4, false, "")
	proof["negative_length"] = neg.get("length") == -4
	var w: Dictionary = state.source_save_file_reader_read_chunk_reads_state(2147483648, false, "")
	proof["int_wrap"] = w.get("length") == -2147483648
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveFileReaderReadChunkReadsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
