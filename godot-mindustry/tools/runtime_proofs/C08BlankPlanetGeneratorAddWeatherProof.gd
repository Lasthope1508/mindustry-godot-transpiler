extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var weather: Array = ["rain", "fog"]
	var result: Dictionary = state.source_blank_planet_generator_add_weather_state(weather)
	proof["blank_keeps_identity"] = is_same(result.get("weather"), weather)
	proof["blank_keeps_contents"] = result.get("weather") == ["rain", "fog"]
	proof["blank_order_kept"] = result.get("weather")[0] == "rain" and result.get("weather")[1] == "fog"

	var empty: Array = []
	proof["blank_empty_kept"] = is_same(state.source_blank_planet_generator_add_weather_state(empty).get("weather"), empty) and empty.is_empty()
	proof["blank_no_clear"] = weather.size() == 2

	var single: Array = ["sandstorm"]
	proof["blank_single_entry"] = state.source_blank_planet_generator_add_weather_state(single).get("weather") == ["sandstorm"]
	proof["blank_second_call_same"] = is_same(state.source_blank_planet_generator_add_weather_state(weather).get("weather"), weather)
	proof["blank_result_size"] = result.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BlankPlanetGeneratorAddWeatherProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
