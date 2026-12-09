extends Node

const saves_state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Saves.getSaveSlots() (N2633):
# Saves.getSaveSlots() (core/src/mindustry/game/Saves.java):
# public Seq<SaveSlot> getSaveSlots(){
# return saves;
# Frame: Java Seq<SaveSlot> maps to GD Array of ids (the getBy/list precedent).

	proof["saves_get_save_slots_basic"] = saves_state.source_saves_get_save_slots_state(["a", "b"]).get("save_slots") == ["a", "b"]
	proof["saves_get_save_slots_empty"] = saves_state.source_saves_get_save_slots_state([]).get("save_slots") == []
	proof["saves_get_save_slots_is_array"] = typeof(saves_state.source_saves_get_save_slots_state(["a"]).get("save_slots")) == TYPE_ARRAY
	proof["saves_get_save_slots_idempotent"] = saves_state.source_saves_get_save_slots_state(["a", "b"]) == saves_state.source_saves_get_save_slots_state(["a", "b"])
	proof["saves_get_save_slots_returns_array"] = typeof(saves_state.source_saves_get_save_slots_state(["a"]).get("save_slots")) == TYPE_ARRAY
	proof["saves_get_save_slots_result_has_key"] = saves_state.source_saves_get_save_slots_state(["a"]).has("save_slots")
	proof["saves_get_save_slots_result_size_one"] = saves_state.source_saves_get_save_slots_state(["a"]).size() == 1
	proof["saves_get_save_slots_preserves_order"] = saves_state.source_saves_get_save_slots_state(["x", "y"]).get("save_slots")[1] == "y"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesGetSaveSlotsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
