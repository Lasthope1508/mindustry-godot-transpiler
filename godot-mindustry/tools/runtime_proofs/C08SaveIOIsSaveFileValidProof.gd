extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r1: Dictionary = state.source_save_io_is_save_file_valid_state("saves/1.msav", false)
	proof["valid_when_meta_ok"] = r1.get("valid") == true
	var r2: Dictionary = state.source_save_io_is_save_file_valid_state("saves/1.msav", true)
	proof["invalid_when_meta_throws"] = r2.get("valid") == false
	proof["file_echoed"] = r1.get("file") == "saves/1.msav" and r2.get("file") == "saves/1.msav"
	proof["inflater_wrapped"] = r1.get("inflater") == true and r2.get("inflater") == true
	proof["buffer_size_8192"] = r1.get("buffer_size") == 8192 and r2.get("buffer_size") == 8192
	var r3: Dictionary = state.source_save_io_is_save_file_valid_state("", false)
	proof["empty_path_valid"] = r3.get("valid") == true and r3.get("file") == ""
	var r4: Dictionary = state.source_save_io_is_save_file_valid_state("", true)
	proof["empty_path_invalid"] = r4.get("valid") == false
	var r5: Dictionary = state.source_save_io_is_save_file_valid_state("saves/1.msav", false)
	proof["descriptor_stable"] = r5 == r1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveIOIsSaveFileValidProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
