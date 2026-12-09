extends Node

const saves_state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Saves.SaveSlot.getBuild() (N2632):
# Saves.SaveSlot.getBuild() (core/src/mindustry/game/Saves.java):
#     public int getBuild(){
#         return meta.build;
# meta.build is a plain field read; no live tick is involved.

	proof["saves_save_slot_get_build_basic"] = saves_state.source_saves_save_slot_get_build_state(12345).get("build") == 12345
	proof["saves_save_slot_get_build_zero"] = saves_state.source_saves_save_slot_get_build_state(0).get("build") == 0
	proof["saves_save_slot_get_build_is_int"] = typeof(saves_state.source_saves_save_slot_get_build_state(12345).get("build")) == TYPE_INT
	proof["saves_save_slot_get_build_idempotent"] = saves_state.source_saves_save_slot_get_build_state(12345) == saves_state.source_saves_save_slot_get_build_state(12345)
	proof["saves_save_slot_get_build_returns_int"] = typeof(saves_state.source_saves_save_slot_get_build_state(7).get("build")) == TYPE_INT
	proof["saves_save_slot_get_build_result_has_key"] = saves_state.source_saves_save_slot_get_build_state(7).has("build")
	proof["saves_save_slot_get_build_result_size_one"] = saves_state.source_saves_save_slot_get_build_state(7).size() == 1
	proof["saves_save_slot_get_build_negative"] = saves_state.source_saves_save_slot_get_build_state(-1).get("build") == -1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSlotGetBuildProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
