extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var ok: Dictionary = state.source_save_io_load_file_context_state("saves", "slot1", "msav", "ctx", false, "", "", false, false, "")
	proof["ok_primary_load"] = ok.get("completed") == true and ok.get("used_backup") == false and ok.get("error") == ""
	proof["backup_path_built"] = ok.get("backup_file") == "saves/slot1-backup.msav" and ok.get("file") == "saves/slot1.msav"
	var bak: Dictionary = state.source_save_io_load_file_context_state("saves", "slot1", "msav", "ctx", true, "bad", "root", true, false, "")
	proof["throw_logs_then_backup"] = bak.get("ops")[1] == ["log_err", "bad"] and bak.get("ops")[2] == ["load_backup", "saves/slot1-backup.msav", 8192, "ctx"]
	proof["backup_success_completes"] = bak.get("completed") == true and bak.get("used_backup") == true and bak.get("thrown") == false
	var bak_thr: Dictionary = state.source_save_io_load_file_context_state("saves", "slot1", "msav", "ctx", true, "bad", "root", true, true, "bakbad")
	proof["backup_throw_unwrapped"] = bak_thr.get("error") == "bakbad" and bak_thr.get("thrown") == true and bak_thr.get("completed") == false
	var none: Dictionary = state.source_save_io_load_file_context_state("saves", "slot1", "msav", "ctx", true, "bad", "root", false, false, "")
	proof["no_backup_rethrows_cause"] = none.get("error") == "root" and none.get("cause") == "root" and none.get("used_backup") == false
	proof["buffer_size_8192"] = ok.get("ops")[0] == ["load", "saves/slot1.msav", 8192, "ctx"]
	proof["independent_calls"] = state.source_save_io_load_file_context_state("a", "b", "msav", null, false, "", "", false, false, "").get("file") == "a/b.msav"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveIoLoadFileContextProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
