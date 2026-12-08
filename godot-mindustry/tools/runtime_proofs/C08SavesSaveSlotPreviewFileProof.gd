extends Node

const saves_state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Saves.SaveSlot.previewFile() (N2632):
# Saves.SaveSlot.previewFile() (core/src/mindustry/game/Saves.java):
#     private Fi previewFile(){
#         return mapPreviewDirectory.child("save_slot_" + index() + ".png");
# previewFile() is PRIVATE (Saves.java:373) -- register it as a private accessor.

	proof["saves_save_slot_preview_file_basic"] = saves_state.source_saves_save_slot_preview_file_state("maps/previews", "save1").get("preview_file") == "maps/previews/save_slot_save1.png"
	proof["saves_save_slot_preview_file_other_index"] = saves_state.source_saves_save_slot_preview_file_state("p", "x").get("preview_file") == "p/save_slot_x.png"
	proof["saves_save_slot_preview_file_is_string"] = typeof(saves_state.source_saves_save_slot_preview_file_state("p", "x").get("preview_file")) == TYPE_STRING
	proof["saves_save_slot_preview_file_idempotent"] = saves_state.source_saves_save_slot_preview_file_state("p", "x") == saves_state.source_saves_save_slot_preview_file_state("p", "x")
	proof["saves_save_slot_preview_file_returns_string"] = typeof(saves_state.source_saves_save_slot_preview_file_state("p", "x").get("preview_file")) == TYPE_STRING
	proof["saves_save_slot_preview_file_result_has_key"] = saves_state.source_saves_save_slot_preview_file_state("p", "x").has("preview_file")
	proof["saves_save_slot_preview_file_result_size_one"] = saves_state.source_saves_save_slot_preview_file_state("p", "x").size() == 1
	proof["saves_save_slot_preview_file_prefix"] = saves_state.source_saves_save_slot_preview_file_state("maps/previews", "save1").get("preview_file").begins_with("maps/previews/save_slot_")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSlotPreviewFileProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
