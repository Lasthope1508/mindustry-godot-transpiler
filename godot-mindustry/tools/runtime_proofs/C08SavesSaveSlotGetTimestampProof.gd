extends Node

const saves_state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Saves.SaveSlot.getTimestamp() (N2632):
# Saves.SaveSlot.getTimestamp() (core/src/mindustry/game/Saves.java):
#     public long getTimestamp(){
#         return meta.timestamp;
# Java long maps to GD int (64-bit); the proof pins a value above 2^31 to catch 32-bit truncation.

	proof["saves_save_slot_get_timestamp_basic"] = saves_state.source_saves_save_slot_get_timestamp_state(1700000000000).get("timestamp") == 1700000000000
	proof["saves_save_slot_get_timestamp_zero"] = saves_state.source_saves_save_slot_get_timestamp_state(0).get("timestamp") == 0
	proof["saves_save_slot_get_timestamp_is_int"] = typeof(saves_state.source_saves_save_slot_get_timestamp_state(1700000000000).get("timestamp")) == TYPE_INT
	proof["saves_save_slot_get_timestamp_idempotent"] = saves_state.source_saves_save_slot_get_timestamp_state(1700000000000) == saves_state.source_saves_save_slot_get_timestamp_state(1700000000000)
	proof["saves_save_slot_get_timestamp_returns_int"] = typeof(saves_state.source_saves_save_slot_get_timestamp_state(42).get("timestamp")) == TYPE_INT
	proof["saves_save_slot_get_timestamp_result_has_key"] = saves_state.source_saves_save_slot_get_timestamp_state(42).has("timestamp")
	proof["saves_save_slot_get_timestamp_result_size_one"] = saves_state.source_saves_save_slot_get_timestamp_state(42).size() == 1
	proof["saves_save_slot_get_timestamp_negative"] = saves_state.source_saves_save_slot_get_timestamp_state(-1).get("timestamp") == -1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSlotGetTimestampProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
