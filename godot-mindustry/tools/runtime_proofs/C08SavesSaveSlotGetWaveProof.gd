extends Node

const saves_state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Saves.SaveSlot.getWave() (N2632):
# Saves.SaveSlot.getWave() (core/src/mindustry/game/Saves.java):
#     public int getWave(){
#         return meta.wave;
# meta.wave is a plain field read; no live tick is involved.

	proof["saves_save_slot_get_wave_basic"] = saves_state.source_saves_save_slot_get_wave_state(42).get("wave") == 42
	proof["saves_save_slot_get_wave_zero"] = saves_state.source_saves_save_slot_get_wave_state(0).get("wave") == 0
	proof["saves_save_slot_get_wave_is_int"] = typeof(saves_state.source_saves_save_slot_get_wave_state(42).get("wave")) == TYPE_INT
	proof["saves_save_slot_get_wave_idempotent"] = saves_state.source_saves_save_slot_get_wave_state(42) == saves_state.source_saves_save_slot_get_wave_state(42)
	proof["saves_save_slot_get_wave_returns_int"] = typeof(saves_state.source_saves_save_slot_get_wave_state(7).get("wave")) == TYPE_INT
	proof["saves_save_slot_get_wave_result_has_key"] = saves_state.source_saves_save_slot_get_wave_state(7).has("wave")
	proof["saves_save_slot_get_wave_result_size_one"] = saves_state.source_saves_save_slot_get_wave_state(7).size() == 1
	proof["saves_save_slot_get_wave_large"] = saves_state.source_saves_save_slot_get_wave_state(999).get("wave") == 999

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSlotGetWaveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
