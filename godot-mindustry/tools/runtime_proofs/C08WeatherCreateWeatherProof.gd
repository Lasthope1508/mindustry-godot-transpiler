extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Weather.createWeather(Weather, float, float, float, float) (N2760, core/src/mindustry/type/Weather.java)
	var weather: Dictionary = {"name": "rain"}
	var entity: Dictionary = {"intensity": 0.0, "life": 0.0, "wind": Vector2.ZERO}
	var result: Dictionary = state.source_weather_create_weather_state(weather, 0.5, 900.0, 2.5, -1.5, entity)
	proof["weather_create_weather_wind"] = entity.get("wind") == Vector2(2.5, -1.5)
	proof["weather_create_weather_clamp"] = state.source_weather_create_weather_state(weather, 7.0, 1.0, 0.0, 0.0, {"intensity": 0.0, "life": 0.0, "wind": Vector2.ZERO}).get("entity").get("intensity") == 1.0
	proof["weather_create_weather_life"] = entity.get("life") == 900.0
	proof["weather_create_weather_entity_identity"] = is_same(result.get("entity"), entity)
	proof["weather_create_weather_weather_identity"] = is_same(entity.get("weather"), weather)
	proof["weather_create_weather_ops"] = result.get("entity_ops") == [{"op": "init", "weather": weather}, {"op": "add"}]
	proof["weather_create_weather_result_keys"] = result.keys() == ["entity", "entity_ops"]
	proof["weather_create_weather_wind_negative"] = state.source_weather_create_weather_state(weather, 0.5, 1.0, -3.0, -4.0, {"intensity": 0.0, "life": 0.0, "wind": Vector2.ZERO}).get("entity").get("wind") == Vector2(-3, -4)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WeatherCreateWeatherProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
