extends Node

const saves_state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Saves.SaveSlot.loadPreviewFile() (N2632):
# Saves.SaveSlot.loadPreviewFile() (core/src/mindustry/game/Saves.java):
#     private Fi loadPreviewFile(){
#         return previewFile().sibling(previewFile().name() + ".spreview");
# loadPreviewFile() is PRIVATE (Saves.java:377) -- register it as a private accessor.

	proof["saves_save_slot_load_preview_file_basic"] = saves_state.source_saves_save_slot_load_preview_file_state("maps/previews/save_slot_save1.png").get("load_preview_file") == "maps/previews/save_slot_save1.png.spreview"
	proof["saves_save_slot_load_preview_file_other"] = saves_state.source_saves_save_slot_load_preview_file_state("p/q.png").get("load_preview_file") == "p/q.png.spreview"
	proof["saves_save_slot_load_preview_file_is_string"] = typeof(saves_state.source_saves_save_slot_load_preview_file_state("p/q.png").get("load_preview_file")) == TYPE_STRING
	proof["saves_save_slot_load_preview_file_idempotent"] = saves_state.source_saves_save_slot_load_preview_file_state("p/q.png") == saves_state.source_saves_save_slot_load_preview_file_state("p/q.png")
	proof["saves_save_slot_load_preview_file_returns_string"] = typeof(saves_state.source_saves_save_slot_load_preview_file_state("p/q.png").get("load_preview_file")) == TYPE_STRING
	proof["saves_save_slot_load_preview_file_result_has_key"] = saves_state.source_saves_save_slot_load_preview_file_state("p/q.png").has("load_preview_file")
	proof["saves_save_slot_load_preview_file_result_size_one"] = saves_state.source_saves_save_slot_load_preview_file_state("p/q.png").size() == 1
	proof["saves_save_slot_load_preview_file_suffix"] = saves_state.source_saves_save_slot_load_preview_file_state("p/q.png").get("load_preview_file").ends_with(".spreview")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSlotLoadPreviewFileProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
