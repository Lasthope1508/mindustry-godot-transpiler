extends Node

const game_state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Difficulty.localized() (N2634):
# Difficulty.localized() (core/src/mindustry/game/Difficulty.java):
# public String localized(){
# return Core.bundle.get("difficulty." + name());
# Frame: Bundle lookup is precomputed; the frame hands the localized string.

	proof['difficulty_localized_basic'] = game_state.source_difficulty_localized_state("normal", "Normal").get("localized") == "Normal"
	proof['difficulty_localized_second'] = game_state.source_difficulty_localized_state("hard", "Hard").get("localized") == "Hard"
	proof['difficulty_localized_is_string'] = typeof(game_state.source_difficulty_localized_state("normal", "Normal").get("localized")) == TYPE_STRING
	proof['difficulty_localized_idempotent'] = game_state.source_difficulty_localized_state("normal", "Normal") == game_state.source_difficulty_localized_state("normal", "Normal")
	proof['difficulty_localized_returns_string'] = typeof(game_state.source_difficulty_localized_state("easy", "Easy").get("localized")) == TYPE_STRING
	proof['difficulty_localized_result_has_key'] = game_state.source_difficulty_localized_state("easy", "Easy").has("localized")
	proof['difficulty_localized_result_size_one'] = game_state.source_difficulty_localized_state("easy", "Easy").size() == 1
	proof['difficulty_localized_empty'] = game_state.source_difficulty_localized_state("", "").get("localized") == ""

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DifficultyLocalizedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
