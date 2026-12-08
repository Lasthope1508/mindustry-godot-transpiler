extends Node

const saves_state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Saves.SaveSlot.getMap() (N2632):
# Saves.SaveSlot.getMap() (core/src/mindustry/game/Saves.java):
#     public Map getMap(){
#         return meta.map;
# Map is represented by name/id (Variant) -- GD does not model the live Map object.

	proof["saves_save_slot_get_map_name"] = saves_state.source_saves_save_slot_get_map_state("serpulo").get("map") == "serpulo"
	proof["saves_save_slot_get_map_null"] = saves_state.source_saves_save_slot_get_map_state(null).get("map") == null
	proof["saves_save_slot_get_map_id"] = saves_state.source_saves_save_slot_get_map_state(5).get("map") == 5
	proof["saves_save_slot_get_map_null_is_nil"] = typeof(saves_state.source_saves_save_slot_get_map_state(null).get("map")) == TYPE_NIL
	proof["saves_save_slot_get_map_idempotent"] = saves_state.source_saves_save_slot_get_map_state("serpulo") == saves_state.source_saves_save_slot_get_map_state("serpulo")
	proof["saves_save_slot_get_map_returns_string"] = typeof(saves_state.source_saves_save_slot_get_map_state("serpulo").get("map")) == TYPE_STRING
	proof["saves_save_slot_get_map_result_has_key"] = saves_state.source_saves_save_slot_get_map_state("serpulo").has("map")
	proof["saves_save_slot_get_map_result_size_one"] = saves_state.source_saves_save_slot_get_map_state("serpulo").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSlotGetMapProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
