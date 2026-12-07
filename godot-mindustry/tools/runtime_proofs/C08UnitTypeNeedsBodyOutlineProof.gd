extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnitType.needsBodyOutline() (N2608):
	# UnitType.needsBodyOutline()
	# (UnitType.java:1217-1219):
	#     public boolean needsBodyOutline(){
	#         return alwaysCreateOutline;
	#     }
	# A pure accessor returning the
	# alwaysCreateOutline field directly
	# (UnitType.java:256, default false): the frame
	# carries the precomputed bool, and the GD
	# function is the identity on it.
	# TRAP (bool, not int): Dictionary equality in
	# Godot 4 is type-strict -- the value is a real
	# bool, not int 0/1.

	# True stays true.
	proof["needs_body_outline_true_is_true"] = registry_state.source_unit_type_needs_body_outline_state(true).get("needs_body_outline") == true

	# False stays false.
	proof["needs_body_outline_false_is_false"] = registry_state.source_unit_type_needs_body_outline_state(false).get("needs_body_outline") == false

	# The result carries exactly the one envelope key.
	var result: Dictionary = registry_state.source_unit_type_needs_body_outline_state(true)
	proof["needs_body_outline_returns_one_key_envelope"] = result.size() == 1 and result.has("needs_body_outline")

	# The value is a real bool, not int 1
	# (Dictionary equality is type-strict).
	proof["needs_body_outline_returns_bool_not_int"] = typeof(result.get("needs_body_outline")) == TYPE_BOOL

	# The value is not an int at all (hence not the
	# int 1): a bool true and an int 1 are different
	# values in Godot 4. (A direct `!= 1` comparison
	# is a script error in GDScript: bool and int
	# are invalid operands for `!=`.)
	proof["needs_body_outline_true_not_int_one"] = typeof(result.get("needs_body_outline")) != TYPE_INT

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = registry_state.source_unit_type_needs_body_outline_state(true)
	proof["needs_body_outline_deterministic"] = again == result

	# A further call agrees as well -- the function
	# keeps no state between calls.
	var third: Dictionary = registry_state.source_unit_type_needs_body_outline_state(true)
	proof["needs_body_outline_stateless_across_calls"] = third == result

	# The result carries the needs_body_outline key.
	proof["needs_body_outline_result_has_needs_body_outline_key"] = result.has("needs_body_outline")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitTypeNeedsBodyOutlineProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
