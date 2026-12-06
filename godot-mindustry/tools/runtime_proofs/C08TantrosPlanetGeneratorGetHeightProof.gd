extends Node

const generator_state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TantrosPlanetGenerator.getHeight(Vec3) (N2594):
	# TantrosPlanetGenerator.getHeight(Vec3) (TantrosPlanetGenerator.java:28-30):
	#     public float getHeight(Vec3 position){
	#         return 0;
	#     }
	# A trivial-default constant: the Java int
	# literal 0 becomes the GD float 0.0. The
	# function takes no params (the N2486 zero-param
	# precedent) -- the Vec3 position is not
	# modeled, the constant needs no frame value.
	# The proof calls the pure function with no
	# inputs (no live tick, no game state) and pins
	# the constant 0.0 as a real float.
	# TRAP (do not invent an input): the constant
	# needs no frame value. TRAP (float, not int):
	# the Java int literal is a GD float here.

	# The value is exactly the constant 0.0.
	var result: Dictionary = generator_state.source_tantros_planet_generator_get_height_state()
	proof["get_height_returns_zero"] = result.get("height") == 0.0

	# The result carries exactly the one envelope key.
	proof["get_height_returns_one_key_envelope"] = result.size() == 1 and result.has("height")

	# The value is a real float, not an int.
	proof["get_height_returns_float"] = typeof(result.get("height")) == TYPE_FLOAT

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = generator_state.source_tantros_planet_generator_get_height_state()
	proof["get_height_deterministic"] = again == result

	# A further call agrees as well -- the function
	# keeps no state between calls.
	var third: Dictionary = generator_state.source_tantros_planet_generator_get_height_state()
	proof["get_height_stateless_across_calls"] = third == result

	# The result carries the height key.
	proof["get_height_result_has_height_key"] = result.has("height")

	# The value is a float, never an int.
	proof["get_height_is_float_not_int"] = typeof(result.get("height")) != TYPE_INT

	# The value is never null.
	proof["get_height_not_null"] = result.get("height") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TantrosPlanetGeneratorGetHeightProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
