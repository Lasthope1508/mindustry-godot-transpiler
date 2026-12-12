extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var fm: Dictionary = {"version": 13, "map": "file"}
	var bm: Dictionary = {"version": 12, "map": "backup"}
	var r1: Dictionary = state.source_save_io_get_meta_state("saves/1.msav", "saves/1-backup.msav", fm, false, "", bm, false, "")
	proof["file_meta_returned"] = r1.get("meta") == fm and r1.get("throws") == false
	proof["file_source"] = r1.get("source") == "file"
	proof["no_log_on_success"] = r1.get("logged_error") == "" and r1.get("error") == ""
	var r2: Dictionary = state.source_save_io_get_meta_state("saves/1.msav", "saves/1-backup.msav", fm, true, "bad header", bm, false, "")
	proof["backup_fallback"] = r2.get("meta") == bm and r2.get("source") == "backup" and r2.get("throws") == false
	proof["logged_file_error"] = r2.get("logged_error") == "bad header"
	var r3: Dictionary = state.source_save_io_get_meta_state("saves/1.msav", "saves/1-backup.msav", fm, true, "bad header", bm, true, "backup corrupt")
	proof["backup_throw_propagates"] = r3.get("throws") == true and r3.get("error") == "backup corrupt" and r3.get("meta") == null
	proof["meta_identity"] = is_same(r1.get("meta"), fm) and is_same(r2.get("meta"), bm)
	proof["paths_echoed"] = r1.get("file") == "saves/1.msav" and r1.get("backup_file") == "saves/1-backup.msav"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveIOGetMetaProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
