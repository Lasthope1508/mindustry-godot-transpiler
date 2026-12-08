extends Node

const game_state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Difficulty.percentStat(float) (N2634):
# Difficulty.percentStat(float) (core/src/mindustry/game/Difficulty.java):
# static String percentStat(float val){
# return ((int)(val * 100 - 100) > 0 ? "[negstat]+" : "[stat]") + (int)(val * 100 - 100) + "%[]";
# Frame: Java (int) truncates toward zero; GD int() does the same.

	proof['difficulty_percent_stat_positive'] = game_state.source_difficulty_percent_stat_state(1.5).get("stat") == "[negstat]+50%[]"
	proof['difficulty_percent_stat_zero'] = game_state.source_difficulty_percent_stat_state(1.0).get("stat") == "[stat]0%[]"
	proof['difficulty_percent_stat_negative'] = game_state.source_difficulty_percent_stat_state(0.5).get("stat") == "[stat]-50%[]"
	proof['difficulty_percent_stat_truncate_negative'] = game_state.source_difficulty_percent_stat_state(0.995).get("stat") == "[stat]0%[]"
	proof['difficulty_percent_stat_is_string'] = typeof(game_state.source_difficulty_percent_stat_state(1.5).get("stat")) == TYPE_STRING
	proof['difficulty_percent_stat_idempotent'] = game_state.source_difficulty_percent_stat_state(1.5) == game_state.source_difficulty_percent_stat_state(1.5)
	proof['difficulty_percent_stat_result_has_key'] = game_state.source_difficulty_percent_stat_state(1.5).has("stat")
	proof['difficulty_percent_stat_result_size_one'] = game_state.source_difficulty_percent_stat_state(1.5).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DifficultyPercentStatProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
