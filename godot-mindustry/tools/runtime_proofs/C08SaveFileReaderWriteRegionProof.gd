extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var ok: Dictionary = state.source_save_file_reader_write_region_state("meta", false, "")
	proof["write_chunk_first"] = ok.get("ops")[0][0] == "write_chunk"
	proof["name_in_op"] = ok.get("ops")[0][1] == "meta" and ok.get("ops").size() == 1
	proof["ok_no_error"] = ok.get("error") == "" and ok.get("thrown") == false
	var thr: Dictionary = state.source_save_file_reader_write_region_state("meta", true, "boom")
	proof["throw_error_exact"] = thr.get("error") == "Error writing region \"meta\"."
	proof["cause_kept"] = thr.get("cause") == "boom"
	proof["thrown_flag"] = thr.get("thrown") == true
	proof["empty_name_error"] = state.source_save_file_reader_write_region_state("", true, "x").get("error") == "Error writing region \"\"."
	proof["independent_calls"] = state.source_save_file_reader_write_region_state("y", false, "").get("error") == ""

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveFileReaderWriteRegionProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
