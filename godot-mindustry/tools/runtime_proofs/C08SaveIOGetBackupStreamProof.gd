extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r1: Dictionary = state.source_save_io_get_backup_stream_state("saves/1.msav", "saves/1-backup.msav")
	proof["backup_read"] = r1.get("backup_file") == "saves/1-backup.msav"
	proof["file_echoed"] = r1.get("file") == "saves/1.msav"
	proof["stream_kind"] = r1.get("stream_kind") == "DataInputStream"
	proof["inflater_wrapped"] = r1.get("inflater") == true
	proof["buffer_size_8192"] = r1.get("buffer_size") == 8192
	var r2: Dictionary = state.source_save_io_get_backup_stream_state("", "")
	proof["empty_paths"] = r2.get("file") == "" and r2.get("backup_file") == ""
	proof["distinct_from_file"] = r1.get("backup_file") != r1.get("file")
	var r3: Dictionary = state.source_save_io_get_backup_stream_state("saves/1.msav", "saves/1-backup.msav")
	proof["descriptor_stable"] = r3 == r1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveIOGetBackupStreamProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
