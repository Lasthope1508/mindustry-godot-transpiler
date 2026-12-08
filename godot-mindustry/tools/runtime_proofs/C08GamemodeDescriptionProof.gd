extends Node

const game_state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Gamemode.description() (N2634):
# Gamemode.description() (core/src/mindustry/game/Gamemode.java):
# public String description(){
# return Core.bundle.get("mode." + name() + ".description");
# Frame: Bundle lookup is precomputed; the frame hands the description string.

	proof['gamemode_description_basic'] = game_state.source_gamemode_description_state("survival", "Survive as long as you can.").get("description") == "Survive as long as you can."
	proof['gamemode_description_second'] = game_state.source_gamemode_description_state("sandbox", "Build freely.").get("description") == "Build freely."
	proof['gamemode_description_is_string'] = typeof(game_state.source_gamemode_description_state("survival", "Survive as long as you can.").get("description")) == TYPE_STRING
	proof['gamemode_description_idempotent'] = game_state.source_gamemode_description_state("survival", "Survive as long as you can.") == game_state.source_gamemode_description_state("survival", "Survive as long as you can.")
	proof['gamemode_description_returns_string'] = typeof(game_state.source_gamemode_description_state("sandbox", "Build freely.").get("description")) == TYPE_STRING
	proof['gamemode_description_result_has_key'] = game_state.source_gamemode_description_state("sandbox", "Build freely.").has("description")
	proof['gamemode_description_result_size_one'] = game_state.source_gamemode_description_state("sandbox", "Build freely.").size() == 1
	proof['gamemode_description_empty'] = game_state.source_gamemode_description_state("", "").get("description") == ""

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GamemodeDescriptionProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
