extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var ok: Dictionary = state.source_save_file_reader_read_region_state("meta", 10, 14, false, "")
	proof["reset_first"] = ok.get("ops")[0] == ["reset_count"]
	proof["read_chunk_second"] = ok.get("ops")[1] == ["read_chunk", "meta"]
	proof["ok_no_error"] = ok.get("error") == "" and ok.get("thrown") == false and ok.get("actual") == 10
	var bad: Dictionary = state.source_save_file_reader_read_region_state("meta", 10, 20, false, "")
	proof["mismatch_actual"] = bad.get("actual") == 16 and bad.get("thrown") == true
	proof["mismatch_error_exact"] = bad.get("error") == "Error reading region \"meta\": read length mismatch. Expected: 10; Actual: 16"
	var thr: Dictionary = state.source_save_file_reader_read_region_state("meta", 10, 20, true, "boom")
	proof["cons_throw_error_exact"] = thr.get("error") == "Error reading region \"meta\"."
	proof["cons_throw_cause"] = thr.get("cause") == "boom" and thr.get("thrown") == true
	proof["independent_calls"] = state.source_save_file_reader_read_region_state("x", 0, 4, false, "").get("error") == ""

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveFileReaderReadRegionProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
