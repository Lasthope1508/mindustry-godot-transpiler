extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NetServer.votesRequired() (N2612):
	# NetServer.java:515-516:
	# public int votesRequired(){
	# return 2 + (Groups.player.size() > 4 ? 1 : 0);
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.

	var result: Dictionary = state.source_net_server_votes_required_state(4)
	proof["votes_required_two_at_four_players"] = result.get("votes_required") == 2
	var five: Dictionary = state.source_net_server_votes_required_state(5)
	proof["votes_required_three_at_five_players"] = five.get("votes_required") == 3
	var zero: Dictionary = state.source_net_server_votes_required_state(0)
	proof["votes_required_two_at_zero_players"] = zero.get("votes_required") == 2
	proof["votes_required_is_int"] = typeof(result.get("votes_required")) == TYPE_INT
	proof["votes_required_returns_one_key_envelope"] = result.size() == 1 and result.has("votes_required")
	proof["votes_required_result_has_votes_required_key"] = result.has("votes_required")
	var again: Dictionary = state.source_net_server_votes_required_state(4)
	proof["votes_required_deterministic"] = again == result
	var third: Dictionary = state.source_net_server_votes_required_state(4)
	proof["votes_required_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerVotesRequiredProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
