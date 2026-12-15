extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var weather: Dictionary = {"name": "rain"}
	var entity: Dictionary = {"weather": weather, "life": 120.0, "opacity": 0.8}
	var r: Dictionary = state.source_weather_weather_state_comp_update_state(entity, 1.0)
	proof["weather_comp_update_fade_in"] = is_equal_approx(entity.get("opacity"), 0.5)
	var entity2: Dictionary = {"weather": weather, "life": 300.0, "opacity": 0.0}
	state.source_weather_weather_state_comp_update_state(entity2, 1.0)
	proof["weather_comp_update_lerp_delta"] = is_equal_approx(entity2.get("opacity"), 0.004)
	proof["weather_comp_update_life_decrement"] = entity.get("life") == 119.0 and entity2.get("life") == 299.0
	proof["weather_comp_update_ops_order"] = r.get("ops") == [{"op": "update", "weather": weather}, {"op": "update_effect", "weather": weather}]
	var entity3: Dictionary = {"weather": weather, "life": 0.5, "opacity": 0.1}
	var r3: Dictionary = state.source_weather_weather_state_comp_update_state(entity3, 1.0)
	proof["weather_comp_update_remove"] = r3.get("removed") == true and r3.get("ops").size() == 3 and r3.get("ops")[2] == {"op": "remove"}
	var entity4: Dictionary = {"weather": weather, "life": 1.0, "opacity": 0.1}
	var r4: Dictionary = state.source_weather_weather_state_comp_update_state(entity4, 1.0)
	proof["weather_comp_update_no_remove_at_zero"] = entity4.get("life") == 0.0 and r4.get("removed") == false
	var entity5: Dictionary = {"weather": null, "life": 300.0, "opacity": 0.0}
	var r5: Dictionary = state.source_weather_weather_state_comp_update_state(entity5, 1.0)
	proof["weather_comp_update_null_weather_throws"] = r5.get("throws") == "NullPointerException" and r5.get("ops").is_empty() and entity5.get("life") == 299.0
	proof["weather_comp_update_identity"] = is_same(r.get("entity"), entity) and r.get("throws") == null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WeatherWeatherStateCompUpdateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
