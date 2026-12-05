extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Planet.visible() (N2586):
	# Planet.visible() (Planet.java:529-531):
	#     public boolean visible(){
	#         return visible;
	#     }
	# A pure accessor returning the field value
	# directly (field `visible = true`,
	# Planet.java:103): the frame carries the
	# precomputed bool, and the GD function is the
	# identity on it. The proof drives the function
	# with synthetic frames (no live game state) and
	# pins both values.
	# TRAP (shared name): the Java field `visible`
	# and the method `visible()` share a name -- the
	# GD side has only the function
	# source_planet_visible_state and the result key
	# "visible". TRAP (bool, not int): Dictionary
	# equality in Godot 4 is type-strict -- the
	# value is a real bool, not int 0/1.

	# True stays true.
	proof["visible_true_is_true"] = registry_state.source_planet_visible_state(true).get("visible") == true

	# False stays false.
	proof["visible_false_is_false"] = registry_state.source_planet_visible_state(false).get("visible") == false

	# The result carries exactly the one envelope key.
	var result: Dictionary = registry_state.source_planet_visible_state(true)
	proof["visible_returns_one_key_envelope"] = result.size() == 1 and result.has("visible")

	# The value is a real bool, not int 1
	# (Dictionary equality is type-strict).
	proof["visible_returns_bool_not_int"] = typeof(result.get("visible")) == TYPE_BOOL

	# The value is not an int at all (hence not the
	# int 1): a bool true and an int 1 are different
	# values in Godot 4. (A direct `!= 1` comparison
	# is a script error in GDScript: bool and int
	# are invalid operands for `!=`.)
	proof["visible_true_not_int_one"] = typeof(result.get("visible")) != TYPE_INT

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = registry_state.source_planet_visible_state(true)
	proof["visible_deterministic"] = again == result

	# A further call agrees as well -- the function
	# keeps no state between calls.
	var third: Dictionary = registry_state.source_planet_visible_state(true)
	proof["visible_stateless_across_calls"] = third == result

	# The result carries the visible key.
	proof["visible_result_has_visible_key"] = result.has("visible")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetVisibleProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
