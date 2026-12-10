extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NetServer.isWaitingForPlayers() (N2679):
	# core/src/mindustry/core/NetServer.java:983-994
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var result: Dictionary = state.source_net_server_is_waiting_for_players_state(true, false, [3])
	proof["waiting_one_team"] = result.get("is_waiting_for_players") == true
	proof["waiting_zero_teams"] = state.source_net_server_is_waiting_for_players_state(true, false, []).get("is_waiting_for_players") == true
	proof["not_waiting_two_teams"] = state.source_net_server_is_waiting_for_players_state(true, false, [1, 1]).get("is_waiting_for_players") == false
	proof["zero_counts_ignored"] = state.source_net_server_is_waiting_for_players_state(true, false, [3, 0, 0]).get("is_waiting_for_players") == true
	proof["not_waiting_three_teams"] = state.source_net_server_is_waiting_for_players_state(true, false, [1, 2, 1]).get("is_waiting_for_players") == false
	proof["non_pvp_false"] = state.source_net_server_is_waiting_for_players_state(false, false, [1]).get("is_waiting_for_players") == false
	proof["game_over_false"] = state.source_net_server_is_waiting_for_players_state(true, true, [1]).get("is_waiting_for_players") == false
	proof["waiting_returns_bool_envelope"] = result.size() == 1 and typeof(result.get("is_waiting_for_players")) == TYPE_BOOL

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerIsWaitingForPlayersProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
