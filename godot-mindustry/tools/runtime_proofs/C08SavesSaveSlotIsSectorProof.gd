extends Node

const saves_state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Saves.SaveSlot.isSector() (N2632):
# Saves.SaveSlot.isSector() (core/src/mindustry/game/Saves.java):
#     public boolean isSector(){
#         return getSector() != null;
# isSector() delegates to getSector() in the same slice (A14.11) -- the frame hands the null-ness precomputed.

	proof["saves_save_slot_is_sector_true"] = saves_state.source_saves_save_slot_is_sector_state(true).get("is_sector") == true
	proof["saves_save_slot_is_sector_false"] = saves_state.source_saves_save_slot_is_sector_state(false).get("is_sector") == false
	proof["saves_save_slot_is_sector_true_is_bool"] = typeof(saves_state.source_saves_save_slot_is_sector_state(true).get("is_sector")) == TYPE_BOOL
	proof["saves_save_slot_is_sector_false_is_bool"] = typeof(saves_state.source_saves_save_slot_is_sector_state(false).get("is_sector")) == TYPE_BOOL
	proof["saves_save_slot_is_sector_idempotent"] = saves_state.source_saves_save_slot_is_sector_state(true) == saves_state.source_saves_save_slot_is_sector_state(true)
	proof["saves_save_slot_is_sector_returns_bool"] = typeof(saves_state.source_saves_save_slot_is_sector_state(true).get("is_sector")) == TYPE_BOOL
	proof["saves_save_slot_is_sector_result_has_key"] = saves_state.source_saves_save_slot_is_sector_state(true).has("is_sector")
	proof["saves_save_slot_is_sector_result_size_one"] = saves_state.source_saves_save_slot_is_sector_state(true).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSlotIsSectorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
