extends Node

const state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_saves_save_slot_import_file_state("in/a.msav", "saves/0.msav", "prev/save_slot_0.png", true, true, false, "")
	proof["copy_op"] = r.get("ops")[0] == ["copy_to", "in/a.msav", "saves/0.msav"]
	proof["preview_deleted"] = r.get("ops")[1] == ["delete_preview", "prev/save_slot_0.png"]
	proof["requested_reset"] = r.get("requested_preview") == false
	var noprev: Dictionary = state.source_saves_save_slot_import_file_state("in/a.msav", "saves/0.msav", "prev/save_slot_0.png", false, true, false, "")
	proof["no_preview_keeps_requested"] = noprev.get("requested_preview") == true and noprev.get("ops").size() == 1
	var bad: Dictionary = state.source_saves_save_slot_import_file_state("in/a.msav", "saves/0.msav", "prev/save_slot_0.png", true, true, true, "disk full")
	proof["throw_wrapped"] = bad.get("throws") == true and bad.get("error") == "IOException: disk full"
	proof["throw_skips_preview"] = bad.get("ops").size() == 1 and bad.get("requested_preview") == true
	proof["success_no_throw"] = r.get("throws") == false and r.get("error") == ""
	proof["ops_order"] = r.get("ops") == [["copy_to", "in/a.msav", "saves/0.msav"], ["delete_preview", "prev/save_slot_0.png"]]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSlotImportFileProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
