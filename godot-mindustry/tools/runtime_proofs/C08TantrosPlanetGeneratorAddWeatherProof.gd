extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TantrosPlanetGenerator.addWeather(Sector, Rules) (N2757, core/src/mindustry/maps/planet/TantrosPlanetGenerator.java)
	var sector: Dictionary = {"id": 1}
	var rules: Dictionary = {"waves": true}
	var result: Dictionary = state.source_tantros_planet_generator_add_weather_state(sector, rules)
	proof["tantros_add_weather_ops_empty"] = result.get("ops").is_empty()
	proof["tantros_add_weather_sector_identity"] = is_same(result.get("sector"), sector)
	proof["tantros_add_weather_rules_identity"] = is_same(result.get("rules"), rules)
	var nulls: Dictionary = state.source_tantros_planet_generator_add_weather_state(null, null)
	proof["tantros_add_weather_nulls"] = nulls.get("sector") == null and nulls.get("rules") == null and nulls.get("ops").is_empty()
	proof["tantros_add_weather_fresh_ops"] = not is_same(result.get("ops"), state.source_tantros_planet_generator_add_weather_state(sector, rules).get("ops"))
	proof["tantros_add_weather_inputs_unchanged"] = sector == {"id": 1} and rules == {"waves": true}
	proof["tantros_add_weather_result_keys"] = result.keys() == ["ops", "sector", "rules"]
	proof["tantros_add_weather_repeat_empty"] = state.source_tantros_planet_generator_add_weather_state(sector, rules).get("ops").size() == 0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TantrosPlanetGeneratorAddWeatherProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
