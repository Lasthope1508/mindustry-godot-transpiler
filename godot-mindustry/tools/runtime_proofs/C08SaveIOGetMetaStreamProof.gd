extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var m: Dictionary = {"version": 13, "map": "x"}
	var r1: Dictionary = state.source_save_io_get_meta_stream_state("", 13, true, m, false, "")
	proof["meta_returned"] = r1.get("meta") == m and r1.get("throws") == false and r1.get("error") == ""
	proof["stream_closed_on_success"] = r1.get("stream_closed") == true
	var r2: Dictionary = state.source_save_io_get_meta_stream_state("", 99, false, m, false, "")
	proof["unknown_version_message"] = r2.get("throws") == true and r2.get("error") == "RuntimeException: Unknown save version: 99. Are you trying to load a save from a newer version?" and r2.get("meta") == null
	proof["unknown_version_not_closed"] = r2.get("stream_closed") == false
	var r3: Dictionary = state.source_save_io_get_meta_stream_state("Incorrect header! Expecting: [77, 83, 65, 86]; Actual: [1, 2, 3, 4]", 0, false, m, false, "")
	proof["header_error_wrapped"] = r3.get("throws") == true and r3.get("error") == "RuntimeException: Incorrect header! Expecting: [77, 83, 65, 86]; Actual: [1, 2, 3, 4]" and r3.get("stream_closed") == false
	var r4: Dictionary = state.source_save_io_get_meta_stream_state("", 13, true, m, true, "truncated")
	proof["meta_throw_wrapped"] = r4.get("throws") == true and r4.get("error") == "RuntimeException: truncated" and r4.get("stream_closed") == false
	proof["version_echoed"] = r1.get("version") == 13 and r2.get("version") == 99
	proof["meta_identity"] = is_same(r1.get("meta"), m)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveIOGetMetaStreamProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
