extends Node

const game_state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Difficulty.info() (N2646):
# Difficulty.info() (core/src/mindustry/game/Difficulty.java):
#     public String info(){
#         String res =
#         (enemyHealthMultiplier == 1f ? "" : Core.bundle.format("difficulty.enemyHealthMultiplier", percentStat(enemyHealthMultiplier)) + "\n") +
#         (enemySpawnMultiplier == 1f ? "" : Core.bundle.format("difficulty.enemySpawnMultiplier", percentStat(enemySpawnMultiplier)) + "\n") +
#         (waveTimeMultiplier == 1f ? "" : Core.bundle.format("difficulty.waveTimeMultiplier", percentStatNeg(waveTimeMultiplier)) + "\n");
#
#         return res.isEmpty() ? Core.bundle.get("difficulty.nomodifiers") : res;
# Frame: The frame hands the three multipliers plus the precomputed bundle.format line texts (one per multiplier) and the precomputed "difficulty.nomodifiers" text; GD includes a line only when its multiplier differs from 1.0, appends a trailing newline per line, and falls back to the nomodifiers text when no line applies.

	proof['difficulty_info_value'] = game_state.source_difficulty_info_state(1.25, 1.0, 1.0, "Enemy health: [negstat]+25%[]", "Enemy spawn: [stat]-25%[]", "Wave time: [negstat]+20%[]", "No modifiers").get("info") == "Enemy health: [negstat]+25%[]\n"
	proof['difficulty_info_all_one'] = game_state.source_difficulty_info_state(1.0, 1.0, 1.0, "Enemy health: [negstat]+25%[]", "Enemy spawn: [stat]-25%[]", "Wave time: [negstat]+20%[]", "No modifiers").get("info") == "No modifiers"
	proof['difficulty_info_trailing_newline'] = game_state.source_difficulty_info_state(1.25, 1.0, 0.8, "Enemy health: [negstat]+25%[]", "Enemy spawn: [stat]-25%[]", "Wave time: [negstat]-20%[]", "No modifiers").get("info").ends_with("\n")
	proof['difficulty_info_partial'] = game_state.source_difficulty_info_state(1.0, 0.75, 1.0, "Enemy health: [negstat]+25%[]", "Enemy spawn: [stat]-25%[]", "Wave time: [negstat]+20%[]", "No modifiers").get("info") == "Enemy spawn: [stat]-25%[]\n"
	proof['difficulty_info_returns_string'] = typeof(game_state.source_difficulty_info_state(1.25, 1.0, 1.0, "Enemy health: [negstat]+25%[]", "Enemy spawn: [stat]-25%[]", "Wave time: [negstat]+20%[]", "No modifiers").get("info")) == TYPE_STRING
	proof['difficulty_info_result_has_key'] = game_state.source_difficulty_info_state(1.25, 1.0, 1.0, "Enemy health: [negstat]+25%[]", "Enemy spawn: [stat]-25%[]", "Wave time: [negstat]+20%[]", "No modifiers").has("info")
	proof['difficulty_info_result_size_one'] = game_state.source_difficulty_info_state(1.25, 1.0, 1.0, "Enemy health: [negstat]+25%[]", "Enemy spawn: [stat]-25%[]", "Wave time: [negstat]+20%[]", "No modifiers").size() == 1
	proof['difficulty_info_idempotent'] = game_state.source_difficulty_info_state(1.25, 0.75, 0.8, "Enemy health: [negstat]+25%[]", "Enemy spawn: [stat]-25%[]", "Wave time: [negstat]-20%[]", "No modifiers") == game_state.source_difficulty_info_state(1.25, 0.75, 0.8, "Enemy health: [negstat]+25%[]", "Enemy spawn: [stat]-25%[]", "Wave time: [negstat]-20%[]", "No modifiers")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DifficultyInfoProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
