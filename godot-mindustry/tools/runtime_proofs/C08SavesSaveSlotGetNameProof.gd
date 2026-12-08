extends Node

const saves_state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Saves.SaveSlot.getName() (N2632):
# Saves.SaveSlot.getName() (core/src/mindustry/game/Saves.java):
#     public String getName(){
#         return Core.settings.getString("save-" + index() + "-name", "untitled");
# Settings frame: the settings lookup is resolved by the frame (stored_present / stored_value); the default is the literal untitled.

	proof["saves_save_slot_get_name_present"] = saves_state.source_saves_save_slot_get_name_state(true, "MySave").get("name") == "MySave"
	proof["saves_save_slot_get_name_absent"] = saves_state.source_saves_save_slot_get_name_state(false, "").get("name") == "untitled"
	proof["saves_save_slot_get_name_absent_ignores_value"] = saves_state.source_saves_save_slot_get_name_state(false, "Other").get("name") == "untitled"
	proof["saves_save_slot_get_name_is_string"] = typeof(saves_state.source_saves_save_slot_get_name_state(true, "MySave").get("name")) == TYPE_STRING
	proof["saves_save_slot_get_name_idempotent"] = saves_state.source_saves_save_slot_get_name_state(true, "MySave") == saves_state.source_saves_save_slot_get_name_state(true, "MySave")
	proof["saves_save_slot_get_name_returns_string"] = typeof(saves_state.source_saves_save_slot_get_name_state(true, "MySave").get("name")) == TYPE_STRING
	proof["saves_save_slot_get_name_result_has_key"] = saves_state.source_saves_save_slot_get_name_state(true, "MySave").has("name")
	proof["saves_save_slot_get_name_result_size_one"] = saves_state.source_saves_save_slot_get_name_state(true, "MySave").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSlotGetNameProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
