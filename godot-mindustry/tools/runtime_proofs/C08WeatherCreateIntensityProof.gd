extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Weather.create(float) (N2760, core/src/mindustry/type/Weather.java)
	var weather: Dictionary = {"name": "snow"}
	var entity: Dictionary = {"intensity": 0.0, "life": 0.0, "wind": Vector2.ZERO}
	var result: Dictionary = state.source_weather_create_intensity_state(weather, 0.25, 1200.0, entity)
	proof["weather_create_intensity_value"] = entity.get("intensity") == 0.25
	proof["weather_create_intensity_clamp_high"] = state.source_weather_create_intensity_state(weather, 2.5, 1.0, {"intensity": 0.0, "life": 0.0, "wind": Vector2.ZERO}).get("entity").get("intensity") == 1.0
	proof["weather_create_intensity_clamp_low"] = state.source_weather_create_intensity_state(weather, -0.5, 1.0, {"intensity": 0.0, "life": 0.0, "wind": Vector2.ZERO}).get("entity").get("intensity") == 0.0
	proof["weather_create_intensity_life"] = entity.get("life") == 1200.0
	proof["weather_create_intensity_entity_identity"] = is_same(result.get("entity"), entity)
	proof["weather_create_intensity_weather_identity"] = is_same(entity.get("weather"), weather)
	proof["weather_create_intensity_ops"] = result.get("entity_ops") == [{"op": "init", "weather": weather}, {"op": "add"}]
	proof["weather_create_intensity_result_keys"] = result.keys() == ["entity", "entity_ops"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WeatherCreateIntensityProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
