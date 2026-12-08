extends Node

const game_state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Gamemode.toString() (N2634):
# Gamemode.toString() (core/src/mindustry/game/Gamemode.java):
# public String toString(){
# return Core.bundle.get("mode." + name() + ".name");
# Frame: Bundle lookup is precomputed; the frame hands the display name.

	proof['gamemode_to_string_basic'] = game_state.source_gamemode_to_string_state("survival", "Survival").get("to_string") == "Survival"
	proof['gamemode_to_string_second'] = game_state.source_gamemode_to_string_state("sandbox", "Sandbox").get("to_string") == "Sandbox"
	proof['gamemode_to_string_is_string'] = typeof(game_state.source_gamemode_to_string_state("survival", "Survival").get("to_string")) == TYPE_STRING
	proof['gamemode_to_string_idempotent'] = game_state.source_gamemode_to_string_state("survival", "Survival") == game_state.source_gamemode_to_string_state("survival", "Survival")
	proof['gamemode_to_string_returns_string'] = typeof(game_state.source_gamemode_to_string_state("sandbox", "Sandbox").get("to_string")) == TYPE_STRING
	proof['gamemode_to_string_result_has_key'] = game_state.source_gamemode_to_string_state("sandbox", "Sandbox").has("to_string")
	proof['gamemode_to_string_result_size_one'] = game_state.source_gamemode_to_string_state("sandbox", "Sandbox").size() == 1
	proof['gamemode_to_string_empty'] = game_state.source_gamemode_to_string_state("", "").get("to_string") == ""

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GamemodeToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
