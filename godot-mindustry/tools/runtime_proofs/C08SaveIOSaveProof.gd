extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r1: Dictionary = state.source_save_io_save_state("saves/1.msav", "saves/1-backup.msav", true, false, "")
	proof["exists_success"] = r1.get("moved_to_backup") == true and r1.get("restored") == false and r1.get("throws") == false and r1.get("error") == ""
	var r2: Dictionary = state.source_save_io_save_state("saves/1.msav", "saves/1-backup.msav", true, true, "disk full")
	proof["exists_throw_restores"] = r2.get("moved_to_backup") == true and r2.get("restored") == true and r2.get("throws") == true
	var r3: Dictionary = state.source_save_io_save_state("saves/2.msav", "saves/2-backup.msav", false, false, "")
	proof["absent_success"] = r3.get("moved_to_backup") == false and r3.get("restored") == false and r3.get("throws") == false
	var r4: Dictionary = state.source_save_io_save_state("saves/2.msav", "saves/2-backup.msav", false, true, "io")
	proof["absent_throw_no_restore"] = r4.get("moved_to_backup") == false and r4.get("restored") == false and r4.get("throws") == true
	proof["default_options"] = r1.get("options_default") == true and r1.get("options", {}).get("embed_assets") == false and r1.get("options", {}).get("extra_tags") == null
	proof["ops_order"] = r2.get("ops") == ["move_to_backup", "write", "restore_backup"] and r3.get("ops") == ["write"] and r4.get("ops") == ["write"]
	proof["error_wrapped"] = r2.get("error") == "RuntimeException: disk full" and r4.get("error") == "RuntimeException: io"
	var r5: Dictionary = state.source_save_io_save_options_state("saves/1.msav", "saves/1-backup.msav", true, {"embed_assets": false, "extra_tags": null}, true, "disk full")
	proof["delegate_matches_options"] = r5.get("ops") == r2.get("ops") and r5.get("throws") == r2.get("throws") and r5.get("restored") == r2.get("restored") and r1.get("file") == "saves/1.msav" and r1.get("backup_file") == "saves/1-backup.msav"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveIOSaveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
