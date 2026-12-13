extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Weather.instance() (N2760, core/src/mindustry/type/Weather.java)
	var weather: Dictionary = {"name": "rain"}
	var other: Dictionary = {"name": "snow"}
	var first: Dictionary = {"weather": weather}
	var second: Dictionary = {"weather": weather}
	var entities: Array = [{"weather": other}, first, second]
	var result: Dictionary = state.source_weather_instance_state(weather, entities)
	proof["weather_instance_first_match"] = is_same(result.get("entity"), first)
	proof["weather_instance_visited_short_circuit"] = result.get("visited") == 2
	proof["weather_instance_miss_null"] = state.source_weather_instance_state(other, [first]).get("entity") == null
	proof["weather_instance_miss_visited_all"] = state.source_weather_instance_state(other, [first, second]).get("visited") == 2
	proof["weather_instance_empty"] = state.source_weather_instance_state(weather, []).get("entity") == null and state.source_weather_instance_state(weather, []).get("visited") == 0
	proof["weather_instance_identity_not_equal"] = state.source_weather_instance_state({"name": "rain"}, entities).get("entity") == null
	proof["weather_instance_result_keys"] = result.keys() == ["entity", "visited"]
	proof["weather_instance_input_untouched"] = entities.size() == 3 and is_same(entities[1], first)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WeatherInstanceProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
