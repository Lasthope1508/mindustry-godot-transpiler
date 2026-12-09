extends Node

const game_service_state := preload("res://src/game/SourceGameServiceState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- GameService.getStat(String, int) (N2628):
	#     public int getStat(String name, int def){
	#         return def;
	#     }

	# TRAP: the frame carries precomputed values only -- no live object is read.

	# The default is returned unchanged.
	proof["get_stat_returns_def"] = game_service_state.source_game_service_get_stat_state(5).get("stat") == 5

	# Zero is a valid default.
	proof["get_stat_returns_zero_def"] = game_service_state.source_game_service_get_stat_state(0).get("stat") == 0

	# A negative default passes through unchanged.
	proof["get_stat_returns_negative_def"] = game_service_state.source_game_service_get_stat_state(-3).get("stat") == -3

	# The result is a real int.
	var result: Dictionary = game_service_state.source_game_service_get_stat_state(5)
	proof["get_stat_result_is_int"] = typeof(result.get("stat")) == TYPE_INT

	# The result carries exactly the one envelope key.
	proof["get_stat_returns_one_key_envelope"] = result.size() == 1 and result.has("stat")

	# The result carries the stat key.
	proof["get_stat_result_has_stat_key"] = result.has("stat")

	# The function is deterministic.
	proof["get_stat_deterministic"] = game_service_state.source_game_service_get_stat_state(5) == result

	# The value is never null.
	proof["get_stat_not_null"] = result.get("stat") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GameServiceGetStatProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
