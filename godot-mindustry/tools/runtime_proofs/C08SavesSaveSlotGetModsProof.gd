extends Node

const saves_state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Saves.SaveSlot.getMods() (N2632):
# Saves.SaveSlot.getMods() (core/src/mindustry/game/Saves.java):
#     public String[] getMods(){
#         return meta.mods;
# Java String[] maps to GD Array of Strings (the getBy/list precedent).

	proof["saves_save_slot_get_mods_basic"] = saves_state.source_saves_save_slot_get_mods_state(["a", "b"]).get("mods") == ["a", "b"]
	proof["saves_save_slot_get_mods_empty"] = saves_state.source_saves_save_slot_get_mods_state([]).get("mods") == []
	proof["saves_save_slot_get_mods_is_array"] = typeof(saves_state.source_saves_save_slot_get_mods_state(["a"]).get("mods")) == TYPE_ARRAY
	proof["saves_save_slot_get_mods_idempotent"] = saves_state.source_saves_save_slot_get_mods_state(["a"]) == saves_state.source_saves_save_slot_get_mods_state(["a"])
	proof["saves_save_slot_get_mods_returns_array"] = typeof(saves_state.source_saves_save_slot_get_mods_state([]).get("mods")) == TYPE_ARRAY
	proof["saves_save_slot_get_mods_result_has_key"] = saves_state.source_saves_save_slot_get_mods_state([]).has("mods")
	proof["saves_save_slot_get_mods_result_size_one"] = saves_state.source_saves_save_slot_get_mods_state([]).size() == 1
	proof["saves_save_slot_get_mods_size_two"] = saves_state.source_saves_save_slot_get_mods_state(["x", "y"]).get("mods").size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSlotGetModsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
