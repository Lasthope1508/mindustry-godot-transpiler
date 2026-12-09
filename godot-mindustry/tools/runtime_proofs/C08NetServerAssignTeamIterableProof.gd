extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NetServer.assignTeam(Player, Iterable) (N2612):
	# NetServer.java:523-524:
	# public Team assignTeam(Player current, Iterable<Player> players){
	# return assigner.assign(current, players);
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.

	var result: Dictionary = state.source_net_server_assign_team_iterable_state(2)
	proof["team_is_assigned_team"] = result.get("team") == 2
	proof["team_is_int"] = typeof(result.get("team")) == TYPE_INT
	var zero: Dictionary = state.source_net_server_assign_team_iterable_state(0)
	proof["team_zero_is_valid"] = zero.get("team") == 0
	proof["team_not_null"] = result.get("team") != null
	proof["team_returns_one_key_envelope"] = result.size() == 1 and result.has("team")
	proof["team_result_has_team_key"] = result.has("team")
	var again: Dictionary = state.source_net_server_assign_team_iterable_state(2)
	proof["team_deterministic"] = again == result
	var third: Dictionary = state.source_net_server_assign_team_iterable_state(2)
	proof["team_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerAssignTeamIterableProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
