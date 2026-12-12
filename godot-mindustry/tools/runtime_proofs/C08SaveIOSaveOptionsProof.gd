extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var opts := {"embed_assets": true, "extra_tags": {"a": "b"}}
	var r1: Dictionary = state.source_save_io_save_options_state("saves/1.msav", "saves/1-backup.msav", true, opts, false, "")
	proof["exists_success"] = r1.get("moved_to_backup") == true and r1.get("restored") == false and r1.get("throws") == false and r1.get("error") == ""
	var r2: Dictionary = state.source_save_io_save_options_state("saves/1.msav", "saves/1-backup.msav", true, opts, true, "disk full")
	proof["exists_throw_restores"] = r2.get("moved_to_backup") == true and r2.get("restored") == true and r2.get("throws") == true
	var r3: Dictionary = state.source_save_io_save_options_state("saves/2.msav", "saves/2-backup.msav", false, opts, false, "")
	proof["absent_success"] = r3.get("moved_to_backup") == false and r3.get("restored") == false and r3.get("throws") == false
	var r4: Dictionary = state.source_save_io_save_options_state("saves/2.msav", "saves/2-backup.msav", false, opts, true, "io")
	proof["absent_throw_no_restore"] = r4.get("moved_to_backup") == false and r4.get("restored") == false and r4.get("throws") == true
	proof["ops_order"] = r1.get("ops") == ["move_to_backup", "write"] and r2.get("ops") == ["move_to_backup", "write", "restore_backup"] and r3.get("ops") == ["write"] and r4.get("ops") == ["write"]
	proof["error_wrapped"] = r2.get("error") == "RuntimeException: disk full" and r4.get("error") == "RuntimeException: io"
	proof["options_identity"] = is_same(r1.get("options"), opts)
	proof["paths_echoed"] = r1.get("file") == "saves/1.msav" and r1.get("backup_file") == "saves/1-backup.msav"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveIOSaveOptionsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
