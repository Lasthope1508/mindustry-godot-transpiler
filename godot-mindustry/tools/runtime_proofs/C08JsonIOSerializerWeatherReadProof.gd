extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_serializer_weather_read_state("rain", "rain_weather", "Weather")
	proof["result_returned"] = r.get("result") == "rain_weather"
	proof["op_shape"] = r.get("ops") == [["get_by_name", "weather", "rain"]]
	proof["completed"] = r.get("completed") == true
	proof["null_result_kept"] = state.source_json_io_serializer_weather_read_state("bogus", null, null).get("result") == null
	proof["null_name_lookup"] = state.source_json_io_serializer_weather_read_state(null, null, null).get("ops") == [["get_by_name", "weather", null]]
	proof["type_ignored"] = state.source_json_io_serializer_weather_read_state("rain", "rain_weather", "Other").get("result") == "rain_weather"
	proof["name_verbatim"] = state.source_json_io_serializer_weather_read_state("snow", "snowing", null).get("ops") == [["get_by_name", "weather", "snow"]]
	proof["no_fallback"] = state.source_json_io_serializer_weather_read_state("bogus", null, null).get("completed") == true
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOSerializerWeatherReadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
