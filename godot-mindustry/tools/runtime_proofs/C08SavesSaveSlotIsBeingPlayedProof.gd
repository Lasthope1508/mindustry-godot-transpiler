extends Node

const saves_state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Saves.SaveSlot.isBeingPlayed() (N2633):
# Saves.SaveSlot.isBeingPlayed() (core/src/mindustry/game/Saves.java):
# public boolean isBeingPlayed(){
# return getCurrent() == this;
# Frame: Identity comparison getCurrent() == this is resolved by the frame to a boolean; GD never compares objects.

	proof["saves_save_slot_is_being_played_basic_true"] = saves_state.source_saves_save_slot_is_being_played_state(true).get("is_being_played") == true
	proof["saves_save_slot_is_being_played_false"] = saves_state.source_saves_save_slot_is_being_played_state(false).get("is_being_played") == false
	proof["saves_save_slot_is_being_played_is_bool"] = typeof(saves_state.source_saves_save_slot_is_being_played_state(true).get("is_being_played")) == TYPE_BOOL
	proof["saves_save_slot_is_being_played_idempotent"] = saves_state.source_saves_save_slot_is_being_played_state(true) == saves_state.source_saves_save_slot_is_being_played_state(true)
	proof["saves_save_slot_is_being_played_returns_bool"] = typeof(saves_state.source_saves_save_slot_is_being_played_state(false).get("is_being_played")) == TYPE_BOOL
	proof["saves_save_slot_is_being_played_result_has_key"] = saves_state.source_saves_save_slot_is_being_played_state(true).has("is_being_played")
	proof["saves_save_slot_is_being_played_result_size_one"] = saves_state.source_saves_save_slot_is_being_played_state(true).size() == 1
	proof["saves_save_slot_is_being_played_echo"] = saves_state.source_saves_save_slot_is_being_played_state(false).get("is_being_played") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSlotIsBeingPlayedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
