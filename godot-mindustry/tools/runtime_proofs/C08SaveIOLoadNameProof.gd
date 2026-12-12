extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r1: Dictionary = state.source_save_io_load_name_state("saves", "slot1", false, "")
	proof["child_path"] = r1.get("file") == "saves/slot1.msav"
	proof["hardcoded_msav"] = String(r1.get("file")).ends_with(".msav")
	proof["name_echoed"] = r1.get("save_name") == "slot1"
	proof["delegate_named"] = r1.get("delegate") == "load_file"
	var r2: Dictionary = state.source_save_io_load_name_state("saves", "slot1", true, "corrupt")
	proof["throw_passthrough"] = r2.get("throws") == true and r2.get("error") == "corrupt"
	proof["success_no_error"] = r1.get("throws") == false and r1.get("error") == ""
	var r3: Dictionary = state.source_save_io_load_name_state("saves", "a/b", false, "")
	proof["nested_name_kept"] = r3.get("file") == "saves/a/b.msav"
	var r4: Dictionary = state.source_save_io_load_name_state("saves", "", false, "")
	proof["empty_name_path"] = r4.get("file") == "saves/.msav"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveIOLoadNameProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
