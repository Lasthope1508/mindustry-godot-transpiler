extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.planet(String) (N2573):
	# ContentLoader.planet(String) (ContentLoader.java:360-362):
	#     public Planet planet(String name){
	#         return getByName(ContentType.planet, name);
	#     }
	# A pure delegate into getByName (N2554) with the
	# type fixed to ContentType.planet (ordinal 13,
	# ctype/ContentType.java declares item=0,
	# block=1, mech_UNUSED=2, bullet=3, liquid=4,
	# status=5, unit=6, weather=7, effect_UNUSED=8,
	# sector=9, loadout_UNUSED=10, typeid_UNUSED=11,
	# error=12, planet=13). NO logic is copied: the
	# null-name guard, the null-map guard, the
	# block-only fallback and the map lookup all live
	# in source_content_loader_get_by_name_state. The
	# proof drives the delegate with synthetic frames
	# (no live game state) through every callee
	# branch, and pins that the type is fixed to
	# planet -- "serpulo" resolves to the first
	# PLANET ("serpulo"), never the first item
	# ("copper") or the first block ("stone-wall").
	# TRAP (inherited name semantics): name == null
	# returns null before anything else; a null
	# per-type map returns null; the legacy-name
	# fallback applies ONLY when type ==
	# ContentType.block -- here the type is always
	# planet, so the fallback NEVER applies (unlike
	# block(String), where it always applies); a name
	# absent from the fallback keeps itself, and a
	# name absent from the per-type map returns null.
	# TRAP (no fallback): "water" stays "water" and
	# resolves through the planet map, never remapped
	# to "shallow-water". TRAP (no overload): planet
	# has NO other overload, so no `_string` suffix
	# is needed. TRAP (one content, not a Seq):
	# planet(String) returns a single Planet, unlike
	# planets() (ContentLoader.java:356-358) which
	# returns the whole Seq<Planet>.
	# TRAP (Godot 4.6.2, the N2492 lesson): float
	# zero constants in one script all take the sign
	# of the first zero constant in the file -- this
	# proof uses no float literal at all (all values
	# are strings). Frame layout: name_map is the
	# per-type contentNameMap entry for planet (a
	# Dictionary name -> content identifier);
	# fallback_map is the static modContentNameMap
	# (SaveFileReader.java:70), a Dictionary of
	# legacy -> current block names, passed in as a
	# precomputed input and never consulted for planet.
	var fallback_map: Dictionary = {"water": "shallow-water", "craters": "crater-stone"}
	var planet_map: Dictionary = {"serpulo": "serpulo-planet", "erekir": "erekir-planet", "water": "water-planet"}

	# Normal branch: a name in the planet map returns
	# the planet itself (passthrough). The type is
	# fixed to planet -- "serpulo" is the first
	# PLANET, not the first item or block. Names are
	# real Planets.java fields (serpulo, erekir --
	# Planets.java load()).
	proof["planet_normal_branch"] = (
		registry_state.source_content_loader_planet_state("serpulo", planet_map, fallback_map)["content"] == "serpulo-planet"
		and registry_state.source_content_loader_planet_state("erekir", planet_map, fallback_map)["content"] == "erekir-planet"
	)

	# A null name returns null before anything else
	# -- even before touching the map.
	proof["planet_null_name_is_null"] = (
		registry_state.source_content_loader_planet_state(null, planet_map, fallback_map)["content"] == null
		and registry_state.source_content_loader_planet_state(null, null, fallback_map)["content"] == null
	)

	# A null per-type map returns null, in its own
	# branch after the name check.
	proof["planet_null_map_is_null"] = (
		registry_state.source_content_loader_planet_state("serpulo", null, fallback_map)["content"] == null
		and registry_state.source_content_loader_planet_state("erekir", null, fallback_map)["content"] == null
	)

	# For ContentType.planet the fallback is never
	# consulted: "water" stays "water" (found in the
	# planet map as-is), and "craters" is not
	# remapped either (absent from the planet map).
	# Had the fallback applied, "water" would have
	# become "shallow-water" and missed the map.
	proof["planet_no_block_fallback"] = (
		registry_state.source_content_loader_planet_state("water", planet_map, fallback_map)["content"] == "water-planet"
		and registry_state.source_content_loader_planet_state("craters", planet_map, fallback_map)["content"] == null
	)

	# A name absent from the fallback table keeps
	# itself (get(name, name)) and is looked up
	# unchanged -- "serpulo" is found directly,
	# while an unknown name stays unknown and the
	# map lookup returns null.
	proof["planet_fallback_missing_keeps_name"] = (
		registry_state.source_content_loader_planet_state("serpulo", planet_map, fallback_map)["content"] == "serpulo-planet"
		and registry_state.source_content_loader_planet_state("unknown-thing", planet_map, fallback_map)["content"] == null
	)

	# A name absent from the per-type map returns
	# null (ObjectMap.get default) -- including the
	# empty name, which is a valid String but no
	# planet is registered under it.
	proof["planet_missing_name_is_null"] = (
		registry_state.source_content_loader_planet_state("missing", planet_map, fallback_map)["content"] == null
		and registry_state.source_content_loader_planet_state("", planet_map, fallback_map)["content"] == null
	)

	# The found content is returned as-is
	# (passthrough -- Java returns the reference).
	proof["planet_returns_content_passthrough"] = (
		registry_state.source_content_loader_planet_state("serpulo", planet_map, fallback_map)["content"] == planet_map["serpulo"]
		and registry_state.source_content_loader_planet_state("erekir", planet_map, fallback_map)["content"] == planet_map["erekir"]
	)

	# The result is the one-key envelope
	# {"content": ...}.
	var envelope: Dictionary = registry_state.source_content_loader_planet_state("serpulo", planet_map, fallback_map)
	var null_envelope: Dictionary = registry_state.source_content_loader_planet_state("missing", planet_map, fallback_map)
	proof["planet_returns_one_key_envelope"] = (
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
	proof_state.write_proof("C08ContentLoaderPlanetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
