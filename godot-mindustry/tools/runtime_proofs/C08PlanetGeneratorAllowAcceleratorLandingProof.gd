extends Node

const generator_state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- PlanetGenerator.allowAcceleratorLanding(Sector) (N2593):
	# PlanetGenerator.allowAcceleratorLanding(Sector) (PlanetGenerator.java:98-100):
	#     public boolean allowAcceleratorLanding(Sector sector){
	#         return sector.planet.allowLaunchToNumbered;
	#     }
	# A field passthrough: the frame carries the
	# planet flag allowLaunchToNumbered
	# (Planet.java:137, `allowLaunchToNumbered =
	# true`) as a precomputed bool -- never the
	# live Sector or Planet. The proof drives the
	# pure function with synthetic frames (no live
	# tick, no game state) and pins both values of
	# the precomputed flag as a real bool.
	# TRAP (do not invent an input): the flag is
	# the whole frame -- no Sector/Planet object
	# is ever passed.

	# The flag false gives false.
	var false_result: Dictionary = generator_state.source_planet_generator_allow_accelerator_landing_state(false)
	proof["allow_accelerator_landing_false"] = false_result.get("allow_accelerator_landing") == false

	# The flag true gives true.
	var true_result: Dictionary = generator_state.source_planet_generator_allow_accelerator_landing_state(true)
	proof["allow_accelerator_landing_true"] = true_result.get("allow_accelerator_landing") == true

	# The result carries exactly the one envelope key.
	proof["allow_accelerator_landing_returns_one_key_envelope"] = true_result.size() == 1 and true_result.has("allow_accelerator_landing")

	# The value is a real bool, not an int.
	proof["allow_accelerator_landing_returns_bool"] = typeof(true_result.get("allow_accelerator_landing")) == TYPE_BOOL

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = generator_state.source_planet_generator_allow_accelerator_landing_state(true)
	proof["allow_accelerator_landing_deterministic"] = again == true_result

	# A further call agrees as well -- the function
	# keeps no state between calls.
	var third: Dictionary = generator_state.source_planet_generator_allow_accelerator_landing_state(true)
	proof["allow_accelerator_landing_stateless_across_calls"] = third == true_result

	# The value is a bool, never an int (bool != int
	# is a script error in GDScript 4.6, so this
	# uses typeof, per the N2583 lesson).
	proof["allow_accelerator_landing_is_bool_not_int"] = typeof(true_result.get("allow_accelerator_landing")) != TYPE_INT

	# The value is never null.
	proof["allow_accelerator_landing_not_null"] = true_result.get("allow_accelerator_landing") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetGeneratorAllowAcceleratorLandingProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
