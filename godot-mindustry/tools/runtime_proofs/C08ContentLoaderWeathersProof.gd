extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.weathers() (N2596):
	# ContentLoader.weathers() (ContentLoader.java:364-366):
	#     public Seq<Weather> weathers(){
	#         return getBy(ContentType.weather);
	#     }
	# A pure delegate into source_content_loader_get_by_state
	# (N2558) with the type ordinal fixed to 7 (weather).
	# The proof drives the function with a synthetic frame
	# (no live game state) and pins every trap. The frame
	# below is synthetic: only ordinals 0 (items, for the
	# fixed-ordinal contrast), 1 (blocks) and 7 (weathers)
	# are populated, so the pins are about order and
	# identity within the frame, not about upstream weather
	# ids. The weather names are real (Weathers.java:34/42/
	# 62: rain, sandstorm, sporestorm, in id order).
	# TRAP (fixed ordinal): the delegate fixes the ordinal
	# to 7 -- weathers() always returns the weather Seq,
	# never another type's Seq. TRAP (id order): the Seq
	# is indexed by content id, so the first element is
	# the id-0 weather and the order is the Seq order.
	# TRAP (alias): Java returns the Seq itself, not a
	# copy -- the returned Array IS the frame entry, so
	# mutating it mutates the frame. TRAP (Seq, not a
	# Weather): weathers() returns the whole Seq<Weather>,
	# unlike weather(String) (ContentLoader.java:368-370)
	# which returns one Weather by name. TRAP (real
	# content names): the snow weather is named
	# "snowing", NOT "snow" (Weathers.java:22 `snow = new
	# ParticleWeather("snowing")`).
	# TRAP (Godot 4.6.2, the N2492 lesson): float zero
	# constants in one script all take the sign of the
	# first zero constant in the file -- this proof uses
	# no float literal at all (all numbers are ints or
	# strings).
	var content_map: Array = [
		["copper", "lead"], # 0 item
		["stone-wall"], # 1 block
		[], # 2 mech_UNUSED
		[], # 3 bullet
		["water"], # 4 liquid
		["burning"], # 5 status
		["dagger"], # 6 unit
		["rain", "sandstorm", "sporestorm"], # 7 weather
		[], # 8 effect_UNUSED
		["groundZero"], # 9 sector
		[], # 10 loadout_UNUSED
		[], # 11 typeid_UNUSED
		[], # 12 error
		["serpulo", "erekir"], # 13 planet
	]

	# Ordinal 7 (weather) returns the weather Seq.
	proof["weathers_returns_weathers"] = (
		registry_state.source_content_loader_weathers_state(content_map)["contents"] == ["rain", "sandstorm", "sporestorm"]
	)

	# The delegate fixes the ordinal to 7: the result
	# equals getBy(7, map) and differs from getBy(0, map).
	proof["weathers_uses_fixed_weather_ordinal"] = (
		registry_state.source_content_loader_weathers_state(content_map)["contents"] == registry_state.source_content_loader_get_by_state(7, content_map)["contents"]
		and registry_state.source_content_loader_weathers_state(content_map)["contents"] != registry_state.source_content_loader_get_by_state(0, content_map)["contents"]
	)

	# Element order is id order: the first element is
	# the id-0 weather.
	proof["weathers_returns_first_weather_by_id"] = (
		registry_state.source_content_loader_weathers_state(content_map)["contents"][0] == "rain"
	)

	# Alias: the returned Array IS the frame entry --
	# appending to it grows the frame entry itself.
	# A fresh frame is used here so the mutation does
	# not leak into the other keys' frames.
	var alias_map: Array = [[], [], [], [], [], [], [], ["rain"]]
	var alias_got: Array = registry_state.source_content_loader_weathers_state(alias_map)["contents"]
	alias_got.append("sandstorm")
	proof["weathers_returns_same_array"] = (
		alias_map[7].size() == 2
		and alias_map[7][1] == "sandstorm"
	)

	# Element order is preserved (id order of the
	# Seq), not sorted or reordered.
	proof["weathers_preserves_element_order"] = (
		registry_state.source_content_loader_weathers_state(content_map)["contents"][0] == "rain"
		and registry_state.source_content_loader_weathers_state(content_map)["contents"][1] == "sandstorm"
		and registry_state.source_content_loader_weathers_state(content_map)["contents"][2] == "sporestorm"
	)

	# The result is the whole Seq<Weather>, not a
	# single Weather.
	proof["weathers_returns_seq_not_single_weather"] = (
		registry_state.source_content_loader_weathers_state(content_map)["contents"] is Array
		and registry_state.source_content_loader_weathers_state(content_map)["contents"].size() == 3
	)

	# An empty weather Seq is a live (empty) Seq, never
	# null.
	var empty_map: Array = [[], [], [], [], [], [], [], [], [], [], [], [], [], []]
	proof["weathers_returns_empty_seq_when_no_weathers"] = (
		registry_state.source_content_loader_weathers_state(empty_map)["contents"] == []
		and registry_state.source_content_loader_weathers_state(empty_map)["contents"].size() == 0
	)

	# The result is the one-key envelope
	# {"contents": Array}.
	var envelope: Dictionary = registry_state.source_content_loader_weathers_state(content_map)
	proof["weathers_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("contents")
		and envelope["contents"] is Array
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderWeathersProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
