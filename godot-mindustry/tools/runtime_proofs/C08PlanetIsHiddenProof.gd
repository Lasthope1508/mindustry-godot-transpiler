extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Planet.isHidden() (N2583):
	# Planet.isHidden() (Planet.java:520-522):
	#     @Override
	#     public boolean isHidden(){
	#         return true;
	#     }
	# A trivial-default constant: a planet is always
	# hidden. The function takes no params (the
	# N2486 zero-param precedent). The proof calls
	# the pure function with no inputs (no live tick,
	# no game state) and pins the constant.
	# TRAP (bool, not int): Dictionary equality in
	# Godot 4 is type-strict -- the value is a real
	# bool true, not int 1. TRAP (do not invent an
	# input): the constant needs no frame value.
	# This slice ports ONLY isHidden: it does not
	# touch getContentType() (N2582, same file) or
	# visible() (a spare for C8-21 BACKUP-D) or
	# hasGrid()/isLandable() (spares for C8-21
	# BACKUP-D).

	# The value is exactly the constant true.
	var result: Dictionary = registry_state.source_planet_is_hidden_state()
	proof["is_hidden_constant_true"] = result.get("is_hidden") == true

	# The result carries exactly the one envelope key.
	proof["is_hidden_returns_one_key_envelope"] = result.size() == 1 and result.has("is_hidden")

	# The value is a real bool, not int 1
	# (Dictionary equality is type-strict).
	proof["is_hidden_returns_bool_not_int"] = typeof(result.get("is_hidden")) == TYPE_BOOL

	# The value is not an int at all (hence not the
	# int 1): a bool true and an int 1 are different
	# values in Godot 4. (A direct `!= 1` comparison
	# is a script error in GDScript: bool and int
	# are invalid operands for `!=`.)
	proof["is_hidden_true_not_int_one"] = typeof(result.get("is_hidden")) != TYPE_INT

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = registry_state.source_planet_is_hidden_state()
	proof["is_hidden_deterministic"] = again == result

	# A further call agrees as well -- the function
	# keeps no state between calls.
	var third: Dictionary = registry_state.source_planet_is_hidden_state()
	proof["is_hidden_stateless_across_calls"] = third == result

	# The result carries the is_hidden key.
	proof["is_hidden_result_has_is_hidden_key"] = result.has("is_hidden")

	# The value is never false.
	proof["is_hidden_not_false"] = result.get("is_hidden") != false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetIsHiddenProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
