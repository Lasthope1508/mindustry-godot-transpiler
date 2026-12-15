extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var weather: Dictionary = {"name": "rain"}
	var entity: Dictionary = {"intensity": 0.5, "life": 100.0}
	var r: Dictionary = state.source_weather_weather_state_comp_init_state(entity, weather)
	proof["weather_comp_init_sets_weather"] = is_same(entity.get("weather"), weather)
	proof["weather_comp_init_identity"] = is_same(r.get("entity"), entity)
	var other: Dictionary = {"name": "snow"}
	state.source_weather_weather_state_comp_init_state(entity, other)
	proof["weather_comp_init_overwrites"] = is_same(entity.get("weather"), other)
	proof["weather_comp_init_fields_kept"] = entity.get("intensity") == 0.5 and entity.get("life") == 100.0
	var entity2: Dictionary = {}
	state.source_weather_weather_state_comp_init_state(entity2, null)
	proof["weather_comp_init_null_weather"] = entity2.has("weather") and entity2.get("weather") == null
	proof["weather_comp_init_result_keys"] = r.has("entity")
	proof["weather_comp_init_repeat_same"] = is_same(state.source_weather_weather_state_comp_init_state(entity, weather).get("entity"), entity)
	proof["weather_comp_init_weather_identity"] = is_same(entity.get("weather"), weather)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WeatherWeatherStateCompInitProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
