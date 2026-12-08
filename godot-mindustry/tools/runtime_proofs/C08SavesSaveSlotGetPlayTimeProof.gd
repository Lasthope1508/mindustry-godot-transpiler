extends Node

const saves_state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Saves.SaveSlot.getPlayTime() (N2632):
# Saves.SaveSlot.getPlayTime() (core/src/mindustry/game/Saves.java):
#     public String getPlayTime(){
#         return Strings.formatMillis(current == this ? totalPlaytime : meta.timePlayed);
# GD does NOT re-format: Strings.formatMillis (arc util, not ported) is received as a precomputed formatted string.

	proof["saves_save_slot_get_play_time_basic"] = saves_state.source_saves_save_slot_get_play_time_state("12:34").get("play_time") == "12:34"
	proof["saves_save_slot_get_play_time_long"] = saves_state.source_saves_save_slot_get_play_time_state("01:02:03").get("play_time") == "01:02:03"
	proof["saves_save_slot_get_play_time_empty"] = saves_state.source_saves_save_slot_get_play_time_state("").get("play_time") == ""
	proof["saves_save_slot_get_play_time_is_string"] = typeof(saves_state.source_saves_save_slot_get_play_time_state("12:34").get("play_time")) == TYPE_STRING
	proof["saves_save_slot_get_play_time_idempotent"] = saves_state.source_saves_save_slot_get_play_time_state("12:34") == saves_state.source_saves_save_slot_get_play_time_state("12:34")
	proof["saves_save_slot_get_play_time_returns_string"] = typeof(saves_state.source_saves_save_slot_get_play_time_state("12:34").get("play_time")) == TYPE_STRING
	proof["saves_save_slot_get_play_time_result_has_key"] = saves_state.source_saves_save_slot_get_play_time_state("12:34").has("play_time")
	proof["saves_save_slot_get_play_time_result_size_one"] = saves_state.source_saves_save_slot_get_play_time_state("12:34").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSlotGetPlayTimeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
