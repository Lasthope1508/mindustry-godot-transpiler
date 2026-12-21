extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_save_file_reader_read_legacy_short_chunk_state(300, false, "")
	proof["happy_length"] = r.get("length") == 300
	proof["happy_ops_order"] = r.get("ops") == [["read_unsigned_short", 300], ["set_chunk_reads_input"], ["runner_accept", 300]]
	proof["happy_not_thrown"] = r.get("thrown") == false and r.get("error") == ""
	var t: Dictionary = state.source_save_file_reader_read_legacy_short_chunk_state(9, true, "bad")
	proof["runner_throw_error"] = t.get("error") == "bad"
	proof["runner_throw_thrown"] = t.get("thrown") == true and t.get("length") == 9
	var mx: Dictionary = state.source_save_file_reader_read_legacy_short_chunk_state(65535, false, "")
	proof["max_length"] = mx.get("length") == 65535
	var w: Dictionary = state.source_save_file_reader_read_legacy_short_chunk_state(70000, false, "")
	proof["wrap_over"] = w.get("length") == 4464
	var neg: Dictionary = state.source_save_file_reader_read_legacy_short_chunk_state(-1, false, "")
	proof["wrap_negative"] = neg.get("length") == 65535
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveFileReaderReadLegacyShortChunkProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
