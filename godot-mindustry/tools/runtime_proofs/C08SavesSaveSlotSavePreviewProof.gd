extends Node

const state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var loaded: Dictionary = state.source_saves_save_slot_save_preview_state("previews/save_slot_1.png.spreview", true, "previews/save_slot_1.png", true, false, "")
	proof["saves_save_preview_unloads_when_loaded"] = loaded.get("ops").front() == ["unload", "previews/save_slot_1.png.spreview"]
	var absent: Dictionary = state.source_saves_save_slot_save_preview_state("previews/save_slot_1.png.spreview", false, "previews/save_slot_1.png", true, false, "")
	proof["saves_save_preview_no_unload_when_absent"] = absent.get("ops") == [["submit_preview_write", "previews/save_slot_1.png"]]
	proof["saves_save_preview_submit_after_unload"] = loaded.get("ops") == [["unload", "previews/save_slot_1.png.spreview"], ["submit_preview_write", "previews/save_slot_1.png"]]
	proof["saves_save_preview_clears_flag"] = loaded.get("requested_preview") == false and absent.get("requested_preview") == false
	var thrown: Dictionary = state.source_saves_save_slot_save_preview_state("previews/save_slot_1.png.spreview", false, "previews/save_slot_1.png", true, true, "png boom")
	proof["saves_save_preview_throw_keeps_flag"] = thrown.get("requested_preview") == true
	proof["saves_save_preview_throw_logs"] = thrown.get("ops") == [["submit_preview_write", "previews/save_slot_1.png"], ["log_err", "png boom"]]
	var already: Dictionary = state.source_saves_save_slot_save_preview_state("previews/save_slot_1.png.spreview", false, "previews/save_slot_1.png", false, true, "png boom")
	proof["saves_save_preview_flag_already_false"] = already.get("requested_preview") == false
	proof["saves_save_preview_two_keys"] = loaded.size() == 2 and loaded.has("ops") and loaded.has("requested_preview")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSlotSavePreviewProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
