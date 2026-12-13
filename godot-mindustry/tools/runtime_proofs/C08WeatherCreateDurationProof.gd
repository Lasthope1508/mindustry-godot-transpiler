extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Weather.create(float, float) (N2760, core/src/mindustry/type/Weather.java)
	var weather: Dictionary = {"name": "fog"}
	var entity: Dictionary = {"intensity": 0.0, "life": 0.0, "wind": Vector2(1, 1)}
	var result: Dictionary = state.source_weather_create_duration_state(weather, 0.75, 600.0, entity)
	proof["weather_create_duration_clamp_high"] = state.source_weather_create_duration_state(weather, 99.0, 1.0, {"intensity": 0.0, "life": 0.0, "wind": Vector2.ZERO}).get("entity").get("intensity") == 1.0
	proof["weather_create_duration_clamp_low"] = state.source_weather_create_duration_state(weather, -99.0, 1.0, {"intensity": 0.0, "life": 0.0, "wind": Vector2.ZERO}).get("entity").get("intensity") == 0.0
	proof["weather_create_duration_mid"] = entity.get("intensity") == 0.75
	proof["weather_create_duration_nan"] = is_nan(state.source_weather_create_duration_state(weather, NAN, 1.0, {"intensity": 0.0, "life": 0.0, "wind": Vector2.ZERO}).get("entity").get("intensity"))
	proof["weather_create_duration_life"] = entity.get("life") == 600.0
	proof["weather_create_duration_entity_identity"] = is_same(result.get("entity"), entity)
	proof["weather_create_duration_ops_order"] = result.get("entity_ops") == [{"op": "init", "weather": weather}, {"op": "add"}]
	proof["weather_create_duration_weather_identity"] = is_same(entity.get("weather"), weather)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WeatherCreateDurationProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
