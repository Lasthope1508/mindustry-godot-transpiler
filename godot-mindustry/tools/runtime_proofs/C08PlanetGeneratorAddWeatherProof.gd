extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _tiles(count: int, floor_name: String, overlay_name: String = "air", darkness: int = 0, liquid: Variant = null, block_is_static: bool = false) -> Array:
	var tiles: Array = []
	for i in range(count):
		tiles.append({"darkness": darkness, "floor": floor_name, "floor_item": null, "overlay": overlay_name, "overlay_item": null, "liquid": liquid, "block_is_static": block_is_static})
	return tiles


func _ready() -> void:
	var proof: Dictionary = {}

	var snow: Dictionary = state.source_planet_generator_add_weather_state(_tiles(35, "snow"), ["rain"], "air", "sand", "water")
	proof["snow_top_floor"] = snow.get("weather") == ["snowing"] and snow.get("has_snow") == true and snow.get("floors") == ["snow"]

	var rain: Dictionary = state.source_planet_generator_add_weather_state(_tiles(35, "stone", "air", 0, "water"), [], "air", "sand", "water")
	proof["rain_and_fog"] = rain.get("weather") == ["rain", "fog"] and rain.get("has_rain") == true

	var desert: Dictionary = state.source_planet_generator_add_weather_state(_tiles(35, "sand"), [], "air", "sand", "water")
	proof["desert_sandstorm"] = desert.get("weather") == ["sandstorm"] and desert.get("has_desert") == true

	var spore: Dictionary = state.source_planet_generator_add_weather_state(_tiles(35, "moss"), [], "air", "sand", "water")
	proof["spore_storm"] = spore.get("weather") == ["sporestorm"] and spore.get("has_spores") == true

	var below: Dictionary = state.source_planet_generator_add_weather_state(_tiles(29, "snow"), ["rain", "fog"], "air", "sand", "water")
	proof["below_threshold_clears"] = below.get("weather") == [] and below.get("floors") == [] and below.get("has_snow") == false

	var dark_tiles: Array = _tiles(40, "snow", "air", 3)
	dark_tiles.append_array(_tiles(35, "stone", "air", 0, "water"))
	var dark: Dictionary = state.source_planet_generator_add_weather_state(dark_tiles, [], "air", "sand", "water")
	proof["darkness_skipped"] = dark.get("weather") == ["rain", "fog"] and dark.get("floors") == ["stone"]

	var static_tiles: Array = _tiles(40, "snow", "air", 0, "water", true)
	static_tiles.append_array(_tiles(35, "stone"))
	var static_result: Dictionary = state.source_planet_generator_add_weather_state(static_tiles, [], "air", "sand", "water")
	proof["static_not_counted_water_content"] = static_result.get("weather") == ["rain", "fog"] and static_result.get("floors") == ["stone"] and static_result.get("has_snow") == false

	var overlay_tiles: Array = _tiles(20, "stone", "snow")
	overlay_tiles.append_array(_tiles(15, "stone"))
	var overlay_result: Dictionary = state.source_planet_generator_add_weather_state(overlay_tiles, [], "air", "sand", "water")
	proof["overlay_counted_air_skipped"] = overlay_result.get("floors") == ["stone"] and overlay_result.get("weather") == []

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetGeneratorAddWeatherProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
