extends Node

const state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var tex := {"id": 1}
	var r: Dictionary = state.source_saves_save_slot_preview_texture_state(true, false, false, "prev.png", tex)
	proof["saves_save_slot_preview_texture_ops"] = r.get("ops") == [["assets_load", "prev.png", "Texture"]]
	proof["saves_save_slot_preview_texture_missing"] = state.source_saves_save_slot_preview_texture_state(false, true, false, "prev.png", tex).get("texture") == null
	proof["saves_save_slot_preview_texture_loaded"] = is_same(state.source_saves_save_slot_preview_texture_state(true, true, false, "prev.png", tex).get("texture"), tex)
	proof["saves_save_slot_preview_texture_request"] = r.get("requested_preview") == true and r.get("texture") == null
	proof["saves_save_slot_preview_texture_already"] = state.source_saves_save_slot_preview_texture_state(true, false, true, "prev.png", tex).get("ops") == []
	proof["saves_save_slot_preview_texture_keys"] = r.keys() == ["ops", "texture", "requested_preview"]
	proof["saves_save_slot_preview_texture_repeatable"] = state.source_saves_save_slot_preview_texture_state(true, false, false, "prev.png", tex).get("ops") == r.get("ops")
	proof["saves_save_slot_preview_texture_not_empty"] = not r.get("ops", []).is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSlotPreviewTextureProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
