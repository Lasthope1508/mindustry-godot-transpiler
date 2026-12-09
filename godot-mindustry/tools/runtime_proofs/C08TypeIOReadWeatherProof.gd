extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readWeather(Reads) (N2650):
	# TypeIO.java:1122-1125:
	# public static Weather readWeather(Reads read){
	# short id = read.s();
	# return id == -1 ? null : content.getByID(ContentType.weather, id);
	# Frame: the GD function receives the
	# already-read short and the weather name the
	# frame resolved from content.getByID; -1
	# means "no weather" and the result is null.

	var result: Dictionary = state.source_type_io_read_weather_state(3, "rain")
	proof["weather_minus_one_is_null"] = state.source_type_io_read_weather_state(-1, null).get("weather") == null
	proof["weather_value_is_name"] = result.get("weather") == "rain"
	proof["weather_is_variant"] = typeof(result.get("weather")) == TYPE_STRING
	proof["weather_returns_one_key_envelope"] = result.size() == 1 and result.has("weather")
	proof["weather_result_has_weather_key"] = result.has("weather")
	var again: Dictionary = state.source_type_io_read_weather_state(3, "rain")
	proof["weather_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_weather_state(3, "rain")
	proof["weather_stateless_across_calls"] = third == result
	proof["weather_zero_is_name"] = state.source_type_io_read_weather_state(0, "fog").get("weather") == "fog"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadWeatherProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
