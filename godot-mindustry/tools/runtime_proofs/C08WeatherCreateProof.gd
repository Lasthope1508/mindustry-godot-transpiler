extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Weather.create() (N2760, core/src/mindustry/type/Weather.java)
	var weather: Dictionary = {"name": "rain"}
	var entity: Dictionary = {"intensity": 9.0, "life": 0.0, "wind": Vector2(3, 4)}
	var result: Dictionary = state.source_weather_create_state(weather, 3600.0, entity)
	proof["weather_create_intensity_one"] = entity.get("intensity") == 1.0
	proof["weather_create_entity_identity"] = is_same(result.get("entity"), entity)
	proof["weather_create_weather_identity"] = is_same(entity.get("weather"), weather)
	proof["weather_create_life_duration"] = entity.get("life") == 3600.0
	proof["weather_create_ops_order"] = result.get("entity_ops") == [{"op": "init", "weather": weather}, {"op": "add"}]
	proof["weather_create_clamp_applied"] = state.source_weather_create_state(weather, 10.0, {"intensity": 9.0, "life": 0.0, "wind": Vector2.ZERO}).get("entity").get("intensity") == 1.0
	proof["weather_create_result_keys"] = result.keys() == ["entity", "entity_ops"]
	proof["weather_create_wind_untouched"] = entity.get("wind") == Vector2(3, 4)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WeatherCreateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
