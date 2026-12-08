extends Node

const saves_state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Saves.SaveSlot.isAutosave() (N2633):
# Saves.SaveSlot.isAutosave() (core/src/mindustry/game/Saves.java):
# public boolean isAutosave(){
# return Core.settings.getBool("save-" + index() + "-autosave", true);
# Frame: Settings frame: the settings lookup is resolved by the frame (stored_present / stored_value); the default is the literal true.

	proof["saves_save_slot_is_autosave_present_true"] = saves_state.source_saves_save_slot_is_autosave_state(true, true).get("is_autosave") == true
	proof["saves_save_slot_is_autosave_present_false"] = saves_state.source_saves_save_slot_is_autosave_state(true, false).get("is_autosave") == false
	proof["saves_save_slot_is_autosave_absent_default_true"] = saves_state.source_saves_save_slot_is_autosave_state(false, false).get("is_autosave") == true
	proof["saves_save_slot_is_autosave_idempotent"] = saves_state.source_saves_save_slot_is_autosave_state(true, true) == saves_state.source_saves_save_slot_is_autosave_state(true, true)
	proof["saves_save_slot_is_autosave_returns_bool"] = typeof(saves_state.source_saves_save_slot_is_autosave_state(true, true).get("is_autosave")) == TYPE_BOOL
	proof["saves_save_slot_is_autosave_result_has_key"] = saves_state.source_saves_save_slot_is_autosave_state(true, true).has("is_autosave")
	proof["saves_save_slot_is_autosave_result_size_one"] = saves_state.source_saves_save_slot_is_autosave_state(true, true).size() == 1
	proof["saves_save_slot_is_autosave_is_bool"] = typeof(saves_state.source_saves_save_slot_is_autosave_state(false, false).get("is_autosave")) == TYPE_BOOL

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSlotIsAutosaveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
