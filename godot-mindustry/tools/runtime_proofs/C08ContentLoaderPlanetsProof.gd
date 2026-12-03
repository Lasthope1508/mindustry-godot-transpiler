extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.planets() (N2576):
	# ContentLoader.planets() (ContentLoader.java:356-358):
	#     public Seq<Planet> planets(){
	#         return getBy(ContentType.planet);
	#     }
	# A pure delegate into source_content_loader_get_by_state
	# (N2558) with the type ordinal fixed to 13 (planet).
	# The proof drives the function with a synthetic frame
	# (no live game state) and pins every trap. The frame
	# below is synthetic: only ordinals 0 (items, unused
	# here), 9 (sectors, for the fixed-ordinal contrast)
	# and 13 (planets) are populated, so the pins are
	# about order and identity within the frame, not
	# about upstream planet ids. The planet names are
	# real (Planets.java: serpulo, erekir -- the two
	# playable planets, in the N2558 frame order).
	# TRAP (fixed ordinal): the delegate fixes the ordinal
	# to 13 -- planets() always returns the planet Seq,
	# never another type's Seq. TRAP (id order): the Seq
	# is indexed by content id, so the first element is
	# the id-0 planet and the order is the Seq order.
	# TRAP (alias): Java returns the Seq itself, not a
	# copy -- the returned Array IS the frame entry, so
	# mutating it mutates the frame. TRAP (Seq, not a
	# Planet): planets() returns the whole Seq<Planet>,
	# unlike planet(String) (N2573) which returns one
	# Planet by name.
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
		[], # 7 weather
		[], # 8 effect_UNUSED
		["groundZero"], # 9 sector
		[], # 10 loadout_UNUSED
		[], # 11 typeid_UNUSED
		[], # 12 error
		["serpulo", "erekir"], # 13 planet
	]

	# Ordinal 13 (planet) returns the planet Seq.
	proof["planets_returns_planets"] = (
		registry_state.source_content_loader_planets_state(content_map)["contents"] == ["serpulo", "erekir"]
	)

	# The delegate fixes the ordinal to 13: the result
	# equals getBy(13, map) and differs from getBy(9, map).
	proof["planets_uses_fixed_planet_ordinal"] = (
		registry_state.source_content_loader_planets_state(content_map)["contents"] == registry_state.source_content_loader_get_by_state(13, content_map)["contents"]
		and registry_state.source_content_loader_planets_state(content_map)["contents"] != registry_state.source_content_loader_get_by_state(9, content_map)["contents"]
	)

	# Element order is id order: the first element is
	# the id-0 planet.
	proof["planets_returns_first_planet_by_id"] = (
		registry_state.source_content_loader_planets_state(content_map)["contents"][0] == "serpulo"
	)

	# Alias: the returned Array IS the frame entry --
	# appending to it grows the frame entry itself.
	# A fresh frame is used here so the mutation does
	# not leak into the other keys' frames.
	var alias_map: Array = [[], [], [], [], [], [], [], [], [], [], [], [], [], ["serpulo"]]
	var alias_got: Array = registry_state.source_content_loader_planets_state(alias_map)["contents"]
	alias_got.append("erekir")
	proof["planets_returns_same_array"] = (
		alias_map[13].size() == 2
		and alias_map[13][1] == "erekir"
	)

	# Element order is preserved (id order of the
	# Seq), not sorted or reordered.
	proof["planets_preserves_element_order"] = (
		registry_state.source_content_loader_planets_state(content_map)["contents"][0] == "serpulo"
		and registry_state.source_content_loader_planets_state(content_map)["contents"][1] == "erekir"
	)

	# The result is the whole Seq<Planet>, not a
	# single Planet.
	proof["planets_returns_seq_not_single_planet"] = (
		registry_state.source_content_loader_planets_state(content_map)["contents"] is Array
		and registry_state.source_content_loader_planets_state(content_map)["contents"].size() == 2
	)

	# An empty planet Seq is a live (empty) Seq, never
	# null.
	var empty_map: Array = [[], [], [], [], [], [], [], [], [], [], [], [], [], []]
	proof["planets_returns_empty_seq_when_no_planets"] = (
		registry_state.source_content_loader_planets_state(empty_map)["contents"] == []
		and registry_state.source_content_loader_planets_state(empty_map)["contents"].size() == 0
	)

	# The result is the one-key envelope
	# {"contents": Array}.
	var envelope: Dictionary = registry_state.source_content_loader_planets_state(content_map)
	proof["planets_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("contents")
		and envelope["contents"] is Array
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderPlanetsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
