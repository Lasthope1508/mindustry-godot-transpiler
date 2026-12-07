extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Sector.hasSave() (N2604):
	# Sector.hasSave() (Sector.java:186-188):
	#     public boolean hasSave(){
	#         return save != null;
	#     }
	# A pure presence check on the @Nullable save
	# field (Sector.java:32): the frame carries the
	# precomputed presence bool, and the GD
	# function is the identity on it. The proof
	# drives the function with synthetic frames
	# (no live game state) and pins both values.
	# TRAP (bool, not int): Dictionary equality in
	# Godot 4 is type-strict -- the value is a real
	# bool, not int 0/1.

	# Present stays true.
	proof["has_save_present_is_true"] = registry_state.source_sector_has_save_state(true).get("has_save") == true

	# Absent stays false.
	proof["has_save_absent_is_false"] = registry_state.source_sector_has_save_state(false).get("has_save") == false

	# The result carries exactly the one envelope key.
	var result: Dictionary = registry_state.source_sector_has_save_state(true)
	proof["has_save_returns_one_key_envelope"] = result.size() == 1 and result.has("has_save")

	# The value is a real bool, not int 1
	# (Dictionary equality is type-strict).
	proof["has_save_returns_bool_not_int"] = typeof(result.get("has_save")) == TYPE_BOOL

	# The value is not an int at all (hence not the
	# int 1): a bool true and an int 1 are different
	# values in Godot 4. (A direct `!= 1` comparison
	# is a script error in GDScript: bool and int
	# are invalid operands for `!=`.)
	proof["has_save_true_not_int_one"] = typeof(result.get("has_save")) != TYPE_INT

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = registry_state.source_sector_has_save_state(true)
	proof["has_save_deterministic"] = again == result

	# A further call agrees as well -- the function
	# keeps no state between calls.
	var third: Dictionary = registry_state.source_sector_has_save_state(true)
	proof["has_save_stateless_across_calls"] = third == result

	# The result carries the has_save key.
	proof["has_save_result_has_has_save_key"] = result.has("has_save")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorHasSaveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
