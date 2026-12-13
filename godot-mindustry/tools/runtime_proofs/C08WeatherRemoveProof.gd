extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Weather.remove() (N2760, core/src/mindustry/type/Weather.java)
	var weather: Dictionary = {"name": "rain"}
	var first: Dictionary = {"weather": weather}
	var entities: Array = [{"weather": {"name": "snow"}}, first, {"weather": weather}]
	var result: Dictionary = state.source_weather_remove_state(weather, entities)
	proof["weather_remove_op"] = result.get("entity_ops") == [{"op": "remove", "entity": first}]
	proof["weather_remove_entity_identity"] = is_same(result.get("entity"), first)
	proof["weather_remove_miss_no_op"] = state.source_weather_remove_state(weather, [{"weather": {"name": "rain"}}]).get("entity_ops") == []
	proof["weather_remove_empty_no_op"] = state.source_weather_remove_state(weather, []).get("entity_ops") == [] and state.source_weather_remove_state(weather, []).get("entity") == null
	proof["weather_remove_first_only"] = result.get("entity_ops").size() == 1
	proof["weather_remove_visited"] = result.get("visited") == 2
	proof["weather_remove_result_keys"] = result.keys() == ["entity", "entity_ops", "visited"]
	proof["weather_remove_input_untouched"] = entities.size() == 3

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WeatherRemoveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
