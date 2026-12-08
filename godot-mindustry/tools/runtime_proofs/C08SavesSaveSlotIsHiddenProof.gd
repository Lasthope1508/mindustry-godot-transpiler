extends Node

const saves_state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Saves.SaveSlot.isHidden() (N2632):
# Saves.SaveSlot.isHidden() (core/src/mindustry/game/Saves.java):
#     public boolean isHidden(){
#         return isSector();
# isHidden() delegates to isSector() in the same slice (A14.12) -- the frame hands the delegate result precomputed.

	proof["saves_save_slot_is_hidden_sector_true"] = saves_state.source_saves_save_slot_is_hidden_state(true).get("is_hidden") == true
	proof["saves_save_slot_is_hidden_sector_false"] = saves_state.source_saves_save_slot_is_hidden_state(false).get("is_hidden") == false
	proof["saves_save_slot_is_hidden_true_is_bool"] = typeof(saves_state.source_saves_save_slot_is_hidden_state(true).get("is_hidden")) == TYPE_BOOL
	proof["saves_save_slot_is_hidden_false_is_bool"] = typeof(saves_state.source_saves_save_slot_is_hidden_state(false).get("is_hidden")) == TYPE_BOOL
	proof["saves_save_slot_is_hidden_idempotent"] = saves_state.source_saves_save_slot_is_hidden_state(true) == saves_state.source_saves_save_slot_is_hidden_state(true)
	proof["saves_save_slot_is_hidden_returns_bool"] = typeof(saves_state.source_saves_save_slot_is_hidden_state(true).get("is_hidden")) == TYPE_BOOL
	proof["saves_save_slot_is_hidden_result_has_key"] = saves_state.source_saves_save_slot_is_hidden_state(true).has("is_hidden")
	proof["saves_save_slot_is_hidden_result_size_one"] = saves_state.source_saves_save_slot_is_hidden_state(true).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSlotIsHiddenProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
