extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var ok: Dictionary = state.source_save_io_load_file_state("saves/slot1.msav", false, "")
	proof["file_path_kept"] = ok.get("file") == "saves/slot1.msav"
	proof["context_world"] = ok.get("context") == "world_context"
	proof["delegate_name"] = ok.get("delegate") == "load_file_context"
	proof["ops_order"] = ok.get("ops") == [["load", "saves/slot1.msav", "world_context"]]
	proof["success_no_error"] = ok.get("throws") == false and ok.get("error") == ""
	var bad: Dictionary = state.source_save_io_load_file_state("saves/slot1.msav", true, "SaveException: corrupt")
	proof["throws_flag"] = bad.get("throws") == true
	proof["throws_error"] = bad.get("error") == "SaveException: corrupt" and bad.get("ops") == ok.get("ops")
	proof["error_cleared_on_success"] = state.source_save_io_load_file_state("saves/slot1.msav", false, "stale").get("error") == ""

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveIOLoadFileProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
