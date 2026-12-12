extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r1: Dictionary = state.source_save_io_is_save_valid_state("saves/1.msav", "saves/1-backup.msav", false, false)
	proof["file_valid_short_circuits"] = r1.get("valid") == true and r1.get("checked_backup") == false
	var r2: Dictionary = state.source_save_io_is_save_valid_state("saves/1.msav", "saves/1-backup.msav", true, false)
	proof["backup_saves"] = r2.get("valid") == true and r2.get("file_valid") == false and r2.get("backup_valid") == true
	var r3: Dictionary = state.source_save_io_is_save_valid_state("saves/1.msav", "saves/1-backup.msav", true, true)
	proof["both_invalid"] = r3.get("valid") == false and r3.get("backup_valid") == false
	var r4: Dictionary = state.source_save_io_is_save_valid_state("saves/1.msav", "saves/1-backup.msav", false, true)
	proof["file_valid_backup_bad_ignored"] = r4.get("valid") == true and r4.get("checked_backup") == false
	proof["checked_backup_flag"] = r2.get("checked_backup") == true and r3.get("checked_backup") == true and r1.get("checked_backup") == false
	proof["backup_valid_null_when_skipped"] = r1.get("backup_valid") == null and r4.get("backup_valid") == null
	proof["paths_echoed"] = r1.get("file") == "saves/1.msav" and r1.get("backup_file") == "saves/1-backup.msav"
	proof["both_valid"] = r1.get("file_valid") == true and r2.get("valid") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveIOIsSaveValidProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
