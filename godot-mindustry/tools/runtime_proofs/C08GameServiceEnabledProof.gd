extends Node

const game_service_state := preload("res://src/game/SourceGameServiceState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- GameService.enabled() (N2610):
	# GameService.enabled() (GameService.java:50-52):
	#     public boolean enabled(){
	#         return false;
	#     }
	# The base service is never enabled, so the
	# zero-param GD function returns the constant
	# false in a one-key envelope.
	# TRAP (bool, not int): the result is a real
	# bool -- typeof checks only, never compare a
	# bool against an int.

	# The value is exactly the constant false.
	var result: Dictionary = game_service_state.source_game_service_enabled_state()
	proof["enabled_returns_false"] = result.get("enabled") == false

	# The result is a real bool.
	proof["enabled_result_is_bool"] = typeof(result.get("enabled")) == TYPE_BOOL

	# The result is a bool, never an int.
	proof["enabled_is_bool_not_int"] = typeof(result.get("enabled")) != TYPE_INT

	# The result carries exactly the one envelope key.
	proof["enabled_returns_one_key_envelope"] = result.size() == 1 and result.has("enabled")

	# The result carries the enabled key.
	proof["enabled_result_has_enabled_key"] = result.has("enabled")

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = game_service_state.source_game_service_enabled_state()
	proof["enabled_deterministic"] = again == result

	# A further call agrees as well -- the function
	# keeps no state between calls.
	var third: Dictionary = game_service_state.source_game_service_enabled_state()
	proof["enabled_stateless_across_calls"] = third == result

	# The value is never null.
	proof["enabled_not_null"] = result.get("enabled") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GameServiceEnabledProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
