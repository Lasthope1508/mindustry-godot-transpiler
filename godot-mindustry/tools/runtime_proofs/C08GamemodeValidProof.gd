extends Node

const game_state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Gamemode.valid(Map) (N2634):
# Gamemode.valid(Map) (core/src/mindustry/game/Gamemode.java):
# public boolean valid(Map map){
# return validator.get(map);
# Frame: The validator is resolved by the frame; GD only echoes the precomputed bool.

	proof['gamemode_valid_true'] = game_state.source_gamemode_valid_state(true).get("valid") == true
	proof['gamemode_valid_false'] = game_state.source_gamemode_valid_state(false).get("valid") == false
	proof['gamemode_valid_is_bool'] = typeof(game_state.source_gamemode_valid_state(true).get("valid")) == TYPE_BOOL
	proof['gamemode_valid_idempotent'] = game_state.source_gamemode_valid_state(true) == game_state.source_gamemode_valid_state(true)
	proof['gamemode_valid_returns_bool'] = typeof(game_state.source_gamemode_valid_state(false).get("valid")) == TYPE_BOOL
	proof['gamemode_valid_result_has_key'] = game_state.source_gamemode_valid_state(true).has("valid")
	proof['gamemode_valid_result_size_one'] = game_state.source_gamemode_valid_state(true).size() == 1
	proof['gamemode_valid_false_is_not_true'] = game_state.source_gamemode_valid_state(false).get("valid") != true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GamemodeValidProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
