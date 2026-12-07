extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnlockableContent.isOnPlanet(Planet) (N2605):
	# UnlockableContent.isOnPlanet(Planet)
	# (UnlockableContent.java:132-134):
	#     public boolean isOnPlanet(@Nullable Planet planet){
	#         return planet == null || planet == Planets.sun || shownPlanets.isEmpty() || shownPlanets.contains(planet);
	#     }
	# A pure four-way OR over precomputed bools:
	# the planet is null, the planet is the sun
	# singleton, the shownPlanets set is empty,
	# or the set contains the planet. The proof
	# drives the function with synthetic frames
	# (no live game state) and pins each disjunct
	# alone making the result true, plus the
	# all-false frame making it false.
	# TRAP (bool, not int): Dictionary equality in
	# Godot 4 is type-strict -- the value is a real
	# bool, not int 0/1. TRAP (Godot 4.6.2, the
	# N2583 lesson): bool != int is a script
	# error in GDScript 4.6 -- proofs compare
	# bools with typeof, never `!=`.

	# First disjunct: no planet at all (null) --
	# true even when every other test is false.
	proof["is_on_planet_absent_planet_true"] = registry_state.source_unlockable_content_is_on_planet_state(false, false, false, false).get("is_on_planet") == true

	# Second disjunct: the planet is the sun
	# singleton -- true with a restrictive set.
	proof["is_on_planet_sun_true"] = registry_state.source_unlockable_content_is_on_planet_state(true, true, false, false).get("is_on_planet") == true

	# Third disjunct: the shownPlanets set is
	# empty -- true for any non-sun planet.
	proof["is_on_planet_empty_shown_true"] = registry_state.source_unlockable_content_is_on_planet_state(true, false, true, false).get("is_on_planet") == true

	# Fourth disjunct: the shownPlanets set
	# contains the planet -- true.
	proof["is_on_planet_contains_true"] = registry_state.source_unlockable_content_is_on_planet_state(true, false, false, true).get("is_on_planet") == true

	# No disjunct holds: a present, non-sun
	# planet with a non-empty set that does not
	# contain it -- false.
	proof["is_on_planet_no_disjunct_false"] = registry_state.source_unlockable_content_is_on_planet_state(true, false, false, false).get("is_on_planet") == false

	# The value is a real bool, not int 1
	# (Dictionary equality is type-strict).
	var result: Dictionary = registry_state.source_unlockable_content_is_on_planet_state(true, false, false, false)
	proof["is_on_planet_returns_bool_not_int"] = typeof(result.get("is_on_planet")) == TYPE_BOOL

	# A repeated call with the same frame agrees
	# exactly (the function reads no state).
	var again: Dictionary = registry_state.source_unlockable_content_is_on_planet_state(true, false, false, false)
	proof["is_on_planet_deterministic"] = again == result

	# The result carries exactly the one envelope
	# key.
	proof["is_on_planet_envelope_one_key"] = result.size() == 1 and result.has("is_on_planet")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnlockableContentIsOnPlanetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
