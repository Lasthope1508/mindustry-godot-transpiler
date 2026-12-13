extends Node

const state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_saves_save_slot_export_file_state("saves/0.msav", "out/a.msav", true, true, false, "")
	proof["embed_branch"] = r.get("ops") == [["save_io_write", "out/a.msav", true]]
	var copy: Dictionary = state.source_saves_save_slot_export_file_state("saves/0.msav", "out/a.msav", false, false, false, "")
	proof["copy_branch"] = copy.get("ops") == [["copy_to", "saves/0.msav", "out/a.msav"]]
	var notplayed: Dictionary = state.source_saves_save_slot_export_file_state("saves/0.msav", "out/a.msav", false, true, false, "")
	proof["not_played_copies"] = notplayed.get("embed_assets") == false and notplayed.get("ops")[0][0] == "copy_to"
	var noext: Dictionary = state.source_saves_save_slot_export_file_state("saves/0.msav", "out/a.msav", true, false, false, "")
	proof["played_no_external_copies"] = noext.get("embed_assets") == false and noext.get("ops")[0][0] == "copy_to"
	var bad: Dictionary = state.source_saves_save_slot_export_file_state("saves/0.msav", "out/a.msav", true, true, true, "read only")
	proof["throw_wrapped"] = bad.get("throws") == true and bad.get("error") == "IOException: read only" and bad.get("ops") == [["save_io_write", "out/a.msav", true]]
	proof["success_no_throw"] = r.get("throws") == false and r.get("error") == ""
	proof["embed_flag"] = r.get("embed_assets") == true
	proof["ops_single"] = r.get("ops").size() == 1 and copy.get("ops").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSlotExportFileProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
