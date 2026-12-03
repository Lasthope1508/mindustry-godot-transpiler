extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.weather(String) (N2577):
	# ContentLoader.weather(String) (ContentLoader.java:368-370):
	#     public Weather weather(String name){
	#         return getByName(ContentType.weather, name);
	#     }
	# A pure delegate into getByName (N2554) with the
	# type fixed to ContentType.weather (ordinal 7,
	# ctype/ContentType.java declares item=0,
	# block=1, mech_UNUSED=2, bullet=3, liquid=4,
	# status=5, unit=6, weather=7). NO logic is
	# copied: the null-name guard, the null-map
	# guard, the block-only fallback and the map
	# lookup all live in
	# source_content_loader_get_by_name_state. The
	# proof drives the delegate with synthetic frames
	# (no live game state) through every callee
	# branch, and pins that the type is fixed to
	# weather -- "snowing" resolves to the first
	# WEATHER ("snowing"), never the first item
	# ("copper") or the first block ("stone-wall").
	# TRAP (inherited name semantics): name == null
	# returns null before anything else; a null
	# per-type map returns null; the legacy-name
	# fallback applies ONLY when type ==
	# ContentType.block -- here the type is always
	# weather, so the fallback NEVER applies (unlike
	# block(String), where it always applies); a name
	# absent from the fallback keeps itself, and a
	# name absent from the per-type map returns null.
	# TRAP (real content names): the snow weather is
	# named "snowing", NOT "snow" (Weathers.java:22
	# `snow = new ParticleWeather("snowing")`) -- the
	# other real names are "rain", "sandstorm",
	# "sporestorm", "fog" and "suspend-particles"
	# (Weathers.java:34/42/62/84/105). TRAP (no
	# fallback): "water" stays "water" and resolves
	# through the weather map, never remapped to
	# "shallow-water". TRAP (no overload): weather
	# has NO other overload, so no `_string` suffix
	# is needed. TRAP (one content, not a Seq):
	# weather(String) returns a single Weather, unlike
	# weathers() (ContentLoader.java:364-366) which
	# returns the whole Seq<Weather>.
	# TRAP (Godot 4.6.2, the N2492 lesson): float
	# zero constants in one script all take the sign
	# of the first zero constant in the file -- this
	# proof uses no float literal at all (all values
	# are strings). Frame layout: name_map is the
	# per-type contentNameMap entry for weather (a
	# Dictionary name -> content identifier);
	# fallback_map is the static modContentNameMap
	# (SaveFileReader.java:70), a Dictionary of
	# legacy -> current block names, passed in as a
	# precomputed input and never consulted for weather.
	var fallback_map: Dictionary = {"water": "shallow-water", "craters": "crater-stone"}
	var weather_map: Dictionary = {"snowing": "snowing-weather", "rain": "rain-weather", "sandstorm": "sandstorm-weather", "water": "water-weather"}

	# Normal branch: a name in the weather map returns
	# the weather itself (passthrough). The type is
	# fixed to weather -- "snowing" is the first
	# WEATHER, not the first item or block. Names are
	# real Weathers.java content names ("snowing" for
	# the snow field, "rain", "sandstorm" --
	# Weathers.java load()).
	proof["weather_normal_branch"] = (
		registry_state.source_content_loader_weather_state("snowing", weather_map, fallback_map)["content"] == "snowing-weather"
		and registry_state.source_content_loader_weather_state("rain", weather_map, fallback_map)["content"] == "rain-weather"
		and registry_state.source_content_loader_weather_state("sandstorm", weather_map, fallback_map)["content"] == "sandstorm-weather"
	)

	# A null name returns null before anything else
	# -- even before touching the map.
	proof["weather_null_name_is_null"] = (
		registry_state.source_content_loader_weather_state(null, weather_map, fallback_map)["content"] == null
		and registry_state.source_content_loader_weather_state(null, null, fallback_map)["content"] == null
	)

	# A null per-type map returns null, in its own
	# branch after the name check.
	proof["weather_null_map_is_null"] = (
		registry_state.source_content_loader_weather_state("snowing", null, fallback_map)["content"] == null
		and registry_state.source_content_loader_weather_state("rain", null, fallback_map)["content"] == null
	)

	# For ContentType.weather the fallback is never
	# consulted: "water" stays "water" (found in the
	# weather map as-is), and "craters" is not
	# remapped either (absent from the weather map).
	# Had the fallback applied, "water" would have
	# become "shallow-water" and missed the map.
	proof["weather_no_block_fallback"] = (
		registry_state.source_content_loader_weather_state("water", weather_map, fallback_map)["content"] == "water-weather"
		and registry_state.source_content_loader_weather_state("craters", weather_map, fallback_map)["content"] == null
	)

	# A name absent from the fallback table keeps
	# itself (get(name, name)) and is looked up
	# unchanged -- "snowing" is found directly,
	# while an unknown name stays unknown and the
	# map lookup returns null.
	proof["weather_fallback_missing_keeps_name"] = (
		registry_state.source_content_loader_weather_state("snowing", weather_map, fallback_map)["content"] == "snowing-weather"
		and registry_state.source_content_loader_weather_state("unknown-thing", weather_map, fallback_map)["content"] == null
	)

	# A name absent from the per-type map returns
	# null (ObjectMap.get default) -- including the
	# empty name, which is a valid String but no
	# weather is registered under it. "snow" (the
	# Java field name, not the content name) is
	# also absent and returns null.
	proof["weather_missing_name_is_null"] = (
		registry_state.source_content_loader_weather_state("missing", weather_map, fallback_map)["content"] == null
		and registry_state.source_content_loader_weather_state("", weather_map, fallback_map)["content"] == null
		and registry_state.source_content_loader_weather_state("snow", weather_map, fallback_map)["content"] == null
	)

	# The found content is returned as-is
	# (passthrough -- Java returns the reference).
	proof["weather_returns_content_passthrough"] = (
		registry_state.source_content_loader_weather_state("snowing", weather_map, fallback_map)["content"] == weather_map["snowing"]
		and registry_state.source_content_loader_weather_state("rain", weather_map, fallback_map)["content"] == weather_map["rain"]
	)

	# The result is the one-key envelope
	# {"content": ...}.
	var envelope: Dictionary = registry_state.source_content_loader_weather_state("snowing", weather_map, fallback_map)
	var null_envelope: Dictionary = registry_state.source_content_loader_weather_state("missing", weather_map, fallback_map)
	proof["weather_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("content")
		and envelope["content"] is String
		and null_envelope.size() == 1
		and null_envelope.has("content")
		and null_envelope["content"] == null
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderWeatherProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
