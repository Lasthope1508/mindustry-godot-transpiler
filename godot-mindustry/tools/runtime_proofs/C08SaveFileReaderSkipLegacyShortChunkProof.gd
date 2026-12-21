extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_save_file_reader_skip_legacy_short_chunk_state(40, 40)
	proof["happy_ops_order"] = r.get("ops") == [["read_legacy_short_chunk", 40], ["skip_bytes", 40]]
	proof["happy_not_thrown"] = r.get("thrown") == false and r.get("error") == ""
	proof["happy_length"] = r.get("length") == 40 and r.get("skipped") == 40
	var m: Dictionary = state.source_save_file_reader_skip_legacy_short_chunk_state(40, 17)
	proof["mismatch_error"] = m.get("error") == "Could not skip bytes. Expected length: 40; Actual length: 17"
	proof["mismatch_thrown"] = m.get("thrown") == true
	proof["mismatch_ops_order"] = m.get("ops") == [["read_legacy_short_chunk", 40], ["skip_bytes", 40]]
	var z: Dictionary = state.source_save_file_reader_skip_legacy_short_chunk_state(0, 0)
	proof["zero_length"] = z.get("thrown") == false
	var o: Dictionary = state.source_save_file_reader_skip_legacy_short_chunk_state(3, 9)
	proof["over_skip"] = o.get("thrown") == true and o.get("error") == "Could not skip bytes. Expected length: 3; Actual length: 9"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveFileReaderSkipLegacyShortChunkProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
