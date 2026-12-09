extends Node

const saves_state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Saves.getTotalPlaytime() (N2633):
# Saves.getTotalPlaytime() (core/src/mindustry/game/Saves.java):
# public long getTotalPlaytime(){
# return totalPlaytime;
# Frame: Java long maps to GD int (64-bit); the proof pins a value above 2^31 to catch 32-bit truncation.

	proof["saves_get_total_playtime_basic"] = saves_state.source_saves_get_total_playtime_state(1700000000000).get("total_playtime") == 1700000000000
	proof["saves_get_total_playtime_zero"] = saves_state.source_saves_get_total_playtime_state(0).get("total_playtime") == 0
	proof["saves_get_total_playtime_is_int"] = typeof(saves_state.source_saves_get_total_playtime_state(1700000000000).get("total_playtime")) == TYPE_INT
	proof["saves_get_total_playtime_idempotent"] = saves_state.source_saves_get_total_playtime_state(1700000000000) == saves_state.source_saves_get_total_playtime_state(1700000000000)
	proof["saves_get_total_playtime_returns_int"] = typeof(saves_state.source_saves_get_total_playtime_state(7).get("total_playtime")) == TYPE_INT
	proof["saves_get_total_playtime_result_has_key"] = saves_state.source_saves_get_total_playtime_state(7).has("total_playtime")
	proof["saves_get_total_playtime_result_size_one"] = saves_state.source_saves_get_total_playtime_state(7).size() == 1
	proof["saves_get_total_playtime_above_2_31"] = saves_state.source_saves_get_total_playtime_state(1700000000000).get("total_playtime") > 2147483647

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesGetTotalPlaytimeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
