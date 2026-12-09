extends Node

const game_service_state := preload("res://src/game/SourceGameServiceState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- GameService.isAchieved(String) (N2628):
	#     public boolean isAchieved(String name){
	#         return false;
	#     }

	# TRAP: the frame carries precomputed values only -- no live object is read.

	# The value is exactly the constant false.
	var result: Dictionary = game_service_state.source_game_service_is_achieved_state()
	proof["is_achieved_returns_false"] = result.get("is_achieved") == false

	# The result is a real bool.
	proof["is_achieved_result_is_bool"] = typeof(result.get("is_achieved")) == TYPE_BOOL

	# The result is a bool, never an int.
	proof["is_achieved_is_bool_not_int"] = typeof(result.get("is_achieved")) != TYPE_INT

	# The result carries exactly the one envelope key.
	proof["is_achieved_returns_one_key_envelope"] = result.size() == 1 and result.has("is_achieved")

	# The result carries the is_achieved key.
	proof["is_achieved_result_has_is_achieved_key"] = result.has("is_achieved")

	# The function reads no state, so repeated calls agree exactly.
	var again: Dictionary = game_service_state.source_game_service_is_achieved_state()
	proof["is_achieved_deterministic"] = again == result

	# A further call agrees as well -- the function keeps no state between calls.
	var third: Dictionary = game_service_state.source_game_service_is_achieved_state()
	proof["is_achieved_stateless_across_calls"] = third == result

	# The value is never null.
	proof["is_achieved_not_null"] = result.get("is_achieved") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GameServiceIsAchievedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
