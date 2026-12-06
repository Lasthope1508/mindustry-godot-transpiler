extends Node

const generator_state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SerpuloPlanetGenerator.isEmissive() (N2594):
	# SerpuloPlanetGenerator.isEmissive() (SerpuloPlanetGenerator.java:87-89):
	#     public boolean isEmissive(){
	#         return true;
	#     }
	# A trivial-default constant: Serpulo is always
	# emissive. The function takes no params (the
	# N2486 zero-param precedent). The proof calls
	# the pure function with no inputs (no live tick,
	# no game state) and pins the constant true as a
	# real bool.
	# TRAP (do not invent an input): the constant
	# needs no frame value. TRAP (bool, not int):
	# the value is a real bool -- `bool != int` is a
	# script error in GDScript 4.6 (the N2583
	# lesson), so the proof uses typeof checks.

	# The value is exactly the constant true.
	var result: Dictionary = generator_state.source_serpulo_planet_generator_is_emissive_state()
	proof["is_emissive_returns_true"] = result.get("is_emissive") == true

	# The result carries exactly the one envelope key.
	proof["is_emissive_returns_one_key_envelope"] = result.size() == 1 and result.has("is_emissive")

	# The value is a real bool, not an int.
	proof["is_emissive_returns_bool"] = typeof(result.get("is_emissive")) == TYPE_BOOL

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = generator_state.source_serpulo_planet_generator_is_emissive_state()
	proof["is_emissive_deterministic"] = again == result

	# A further call agrees as well -- the function
	# keeps no state between calls.
	var third: Dictionary = generator_state.source_serpulo_planet_generator_is_emissive_state()
	proof["is_emissive_stateless_across_calls"] = third == result

	# The result carries the is_emissive key.
	proof["is_emissive_result_has_is_emissive_key"] = result.has("is_emissive")

	# The value is a bool, never an int.
	proof["is_emissive_is_bool_not_int"] = typeof(result.get("is_emissive")) != TYPE_INT

	# The value is never null.
	proof["is_emissive_not_null"] = result.get("is_emissive") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SerpuloPlanetGeneratorIsEmissiveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
