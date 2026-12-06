extends Node

const generator_state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- AsteroidGenerator.getSectorSize(Sector) (N2594):
	# AsteroidGenerator.getSectorSize(Sector) (AsteroidGenerator.java:157-159):
	#     public int getSectorSize(Sector sector){
	#         return 500;
	#     }
	# A trivial-default constant: the sector size
	# of an asteroid is always 500. The function
	# takes no params (the N2486 zero-param
	# precedent). The proof calls the pure function
	# with no inputs (no live tick, no game state)
	# and pins the constant 500 as a real int.
	# TRAP (do not invent an input): the constant
	# needs no frame value. TRAP (int, not float):
	# the Java int literal is a GD int here.

	# The value is exactly the constant 500.
	var result: Dictionary = generator_state.source_asteroid_generator_get_sector_size_state()
	proof["get_sector_size_returns_500"] = result.get("sector_size") == 500

	# The result carries exactly the one envelope key.
	proof["get_sector_size_returns_one_key_envelope"] = result.size() == 1 and result.has("sector_size")

	# The value is a real int, not a float.
	proof["get_sector_size_returns_int"] = typeof(result.get("sector_size")) == TYPE_INT

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = generator_state.source_asteroid_generator_get_sector_size_state()
	proof["get_sector_size_deterministic"] = again == result

	# A further call agrees as well -- the function
	# keeps no state between calls.
	var third: Dictionary = generator_state.source_asteroid_generator_get_sector_size_state()
	proof["get_sector_size_stateless_across_calls"] = third == result

	# The result carries the sector_size key.
	proof["get_sector_size_result_has_sector_size_key"] = result.has("sector_size")

	# The value is an int, never a float.
	proof["get_sector_size_is_int_not_float"] = typeof(result.get("sector_size")) != TYPE_FLOAT

	# The value is never null.
	proof["get_sector_size_not_null"] = result.get("sector_size") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AsteroidGeneratorGetSectorSizeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
