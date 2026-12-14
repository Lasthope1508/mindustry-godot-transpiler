extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var s: Dictionary = {"intensity": 0.5}
	var r: Dictionary = state.source_weather_update_state_state(s)
	proof["weather_update_state_identity"] = is_same(r.get("state"), s)
	proof["weather_update_state_no_ops"] = r.get("ops", [1]).is_empty()
	proof["weather_update_state_fields_kept"] = s == {"intensity": 0.5}
	var empty: Dictionary = {}
	proof["weather_update_state_empty_identity"] = is_same(state.source_weather_update_state_state(empty).get("state"), empty)
	proof["weather_update_state_result_keys"] = r.has("state") and r.has("ops")
	proof["weather_update_state_ops_is_array"] = r.get("ops") is Array
	var nested: Dictionary = {"wind": [1.0, 2.0]}
	proof["weather_update_state_nested_kept"] = state.source_weather_update_state_state(nested).get("state").get("wind") == [1.0, 2.0]
	proof["weather_update_state_repeat_same"] = is_same(state.source_weather_update_state_state(s).get("state"), state.source_weather_update_state_state(s).get("state"))

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WeatherUpdateStateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
