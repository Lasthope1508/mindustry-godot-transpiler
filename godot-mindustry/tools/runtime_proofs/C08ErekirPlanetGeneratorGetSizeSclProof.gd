extends Node

const generator_state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ErekirPlanetGenerator.getSizeScl() (N2594):
	# ErekirPlanetGenerator.getSizeScl() (ErekirPlanetGenerator.java:52-54):
	#     public float getSizeScl(){
	#         return 2000 * 1.07f * 6f / 5f;
	#     }
	# A trivial-default constant: the float32 chain
	# 2000 * 1.07f * 6f / 5f evaluates to exactly
	# 2568.0 (verified with struct.pack -- only the
	# final value is pinned, never the
	# intermediates, draft C8-23 §4 trap (3)). The
	# function takes no params (the N2486 zero-param
	# precedent). The proof calls the pure function
	# with no inputs (no live tick, no game state)
	# and pins the constant 2568.0 as a real float.
	# TRAP (do not invent an input): the constant
	# needs no frame value. TRAP (float, not int):
	# the Java expression is a GD float here.

	# The value is exactly the constant 2568.0.
	var result: Dictionary = generator_state.source_erekir_planet_generator_get_size_scl_state()
	proof["get_size_scl_returns_2568"] = result.get("size_scl") == 2568.0

	# The result carries exactly the one envelope key.
	proof["get_size_scl_returns_one_key_envelope"] = result.size() == 1 and result.has("size_scl")

	# The value is a real float, not an int.
	proof["get_size_scl_returns_float"] = typeof(result.get("size_scl")) == TYPE_FLOAT

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = generator_state.source_erekir_planet_generator_get_size_scl_state()
	proof["get_size_scl_deterministic"] = again == result

	# A further call agrees as well -- the function
	# keeps no state between calls.
	var third: Dictionary = generator_state.source_erekir_planet_generator_get_size_scl_state()
	proof["get_size_scl_stateless_across_calls"] = third == result

	# The result carries the size_scl key.
	proof["get_size_scl_result_has_size_scl_key"] = result.has("size_scl")

	# The value is a float, never an int.
	proof["get_size_scl_is_float_not_int"] = typeof(result.get("size_scl")) != TYPE_INT

	# The value is never null.
	proof["get_size_scl_not_null"] = result.get("size_scl") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ErekirPlanetGeneratorGetSizeSclProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
