extends Node

const generator_state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SerpuloPlanetGenerator.allowLanding(Sector) (N2629):
	# SerpuloPlanetGenerator.allowLanding(Sector) (SerpuloPlanetGenerator.java:96-97):
	#     public boolean allowLanding(Sector sector){
	#         return sector.planet.allowLaunchToNumbered && (sector.hasBase() || sector.near().contains(this::allowNumberedLaunch));
	# The proof drives the pure function with
	# synthetic frames (no live tick, no game
	# state). TRAP (near branch): a neighbour
	# counts when it allows a numbered launch,
	# not when it has a base.

	# Flag on, base present: landing allowed.
	proof["allow_landing_all_true"] = generator_state.source_serpulo_planet_generator_allow_landing_state(true, true, true).get("allow_landing") == true

	# Flag off blocks landing even with bases.
	proof["allow_landing_flag_false_blocks"] = generator_state.source_serpulo_planet_generator_allow_landing_state(false, true, true).get("allow_landing") == false

	# Flag on, own base only.
	proof["allow_landing_has_base_only"] = generator_state.source_serpulo_planet_generator_allow_landing_state(true, true, false).get("allow_landing") == true

	# Flag on, neighbour allows a numbered launch only.
	proof["allow_landing_near_launch_only"] = generator_state.source_serpulo_planet_generator_allow_landing_state(true, false, true).get("allow_landing") == true

	# Flag on but no base and no launchable neighbour: no landing.
	proof["allow_landing_no_base_anywhere"] = generator_state.source_serpulo_planet_generator_allow_landing_state(true, false, false).get("allow_landing") == false

	# Flag off with bases present: still no landing.
	proof["allow_landing_flag_false_with_bases"] = generator_state.source_serpulo_planet_generator_allow_landing_state(false, true, false).get("allow_landing") == false

	# The value is a real bool, not an int.
	var result: Dictionary = generator_state.source_serpulo_planet_generator_allow_landing_state(true, true, false)
	proof["allow_landing_returns_bool"] = typeof(result.get("allow_landing")) == TYPE_BOOL

	# The result carries exactly the one envelope key.
	proof["allow_landing_result_has_key"] = result.size() == 1 and result.has("allow_landing")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SerpuloPlanetGeneratorAllowLandingProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
