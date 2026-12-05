extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Planet.isLandable() (N2586):
	# Planet.isLandable() (Planet.java:333-335):
	#     public boolean isLandable(){
	#         return sectors.size > 0;
	#     }
	# A pure predicate on the precomputed sector
	# count: the planet has sectors to land on
	# exactly when the count is positive. The frame
	# carries the count (sectors Planet.java:53) as a
	# real int, never the live sectors Seq. The proof
	# drives the function with synthetic frames (no
	# live game state) and pins the edges: 0 is
	# false, 1 is true, a large count is true, a
	# negative count is false.
	# TRAP (int, not float): sectors.size is an int
	# -- GD compares ints, no float is involved.
	# TRAP (bool, not int): Dictionary equality in
	# Godot 4 is type-strict -- the value is a real
	# bool, not int 0/1.

	# Zero sectors: nothing to land on.
	proof["is_landable_zero_is_false"] = registry_state.source_planet_is_landable_state(0).get("is_landable") == false

	# One sector: landable.
	proof["is_landable_one_is_true"] = registry_state.source_planet_is_landable_state(1).get("is_landable") == true

	# A large sector count: landable.
	proof["is_landable_large_is_true"] = registry_state.source_planet_is_landable_state(1000).get("is_landable") == true

	# A negative count (out of frame, but the
	# predicate is a plain `> 0`): not landable.
	proof["is_landable_negative_is_false"] = registry_state.source_planet_is_landable_state(-1).get("is_landable") == false

	# The result carries exactly the one envelope key.
	var result: Dictionary = registry_state.source_planet_is_landable_state(3)
	proof["is_landable_returns_one_key_envelope"] = result.size() == 1 and result.has("is_landable")

	# The value is a real bool, not int 1
	# (Dictionary equality is type-strict).
	proof["is_landable_returns_bool_not_int"] = typeof(result.get("is_landable")) == TYPE_BOOL

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = registry_state.source_planet_is_landable_state(3)
	proof["is_landable_deterministic"] = again == result

	# A further call agrees as well -- the function
	# keeps no state between calls.
	var third: Dictionary = registry_state.source_planet_is_landable_state(3)
	proof["is_landable_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetIsLandableProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
