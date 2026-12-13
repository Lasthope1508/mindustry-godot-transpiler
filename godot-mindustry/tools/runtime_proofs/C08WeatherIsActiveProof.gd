extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Weather.isActive() (N2760, core/src/mindustry/type/Weather.java)
	var weather: Dictionary = {"name": "rain"}
	var entities: Array = [{"weather": {"name": "snow"}}, {"weather": weather}]
	var result: Dictionary = state.source_weather_is_active_state(weather, entities)
	proof["weather_is_active_true"] = result.get("is_active") == true
	proof["weather_is_active_false"] = state.source_weather_is_active_state(weather, [{"weather": {"name": "rain"}}]).get("is_active") == false
	proof["weather_is_active_empty"] = state.source_weather_is_active_state(weather, []).get("is_active") == false
	proof["weather_is_active_visited"] = result.get("visited") == 2
	proof["weather_is_active_identity_not_equal"] = state.source_weather_is_active_state({"name": "rain"}, entities).get("is_active") == false
	proof["weather_is_active_result_keys"] = result.keys() == ["is_active", "visited"]
	proof["weather_is_active_first_position"] = state.source_weather_is_active_state(weather, [{"weather": weather}]).get("visited") == 1
	proof["weather_is_active_input_untouched"] = entities.size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WeatherIsActiveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
