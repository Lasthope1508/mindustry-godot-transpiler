extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# NetServer.VoteSession.vote(Player, int) (N2753): voted map keyed by
	# uuid and lastIP; lastVote is the bitwise OR of both stored values;
	# votes -= lastVote then += d; both keys store d; message built in GD
	# with votesRequired delegated to the sibling; checkPass delegated to
	# the same-slice sibling.
	var r0: Dictionary = state.source_net_server_vote_session_vote_state({}, 0, "u1", "1.1.1.1", "Ann", "Bob", "u9", 1, 3, ["u1", "u9"], 3600)
	proof["vote_first_yes_counts"] = r0.get("votes") == 1 and r0.get("voted") == {"u1": 1, "1.1.1.1": 1} and r0.get("passed") == false
	var r1: Dictionary = state.source_net_server_vote_session_vote_state({"u1": 1, "1.1.1.1": 1}, 1, "u1", "1.1.1.1", "Ann", "Bob", "u9", -1, 3, ["u1", "u9"], 3600)
	proof["vote_change_of_mind_delta"] = r1.get("votes") == -1 and r1.get("voted") == {"u1": -1, "1.1.1.1": -1}
	var r2: Dictionary = state.source_net_server_vote_session_vote_state({"u0": 1, "1.1.1.1": 1}, 1, "u1", "1.1.1.1", "Ann", "Bob", "u9", 1, 3, ["u0", "u1", "u9"], 3600)
	proof["vote_lastip_key_blocks_double"] = r2.get("votes") == 1 and r2.get("voted") == {"u0": 1, "1.1.1.1": 1, "u1": 1}
	var r3: Dictionary = state.source_net_server_vote_session_vote_state({"u1": 1, "1.1.1.1": -1}, 5, "u1", "1.1.1.1", "Ann", "Bob", "u9", 0, 3, ["u1", "u9"], 3600)
	proof["vote_bitwise_or_last_vote"] = r3.get("votes") == 6
	proof["vote_message_exact"] = r0.get("message") == "[lightgray]Ann[lightgray] has voted on kicking[orange] Bob[lightgray].[accent] (1/2)\n[lightgray]Type[orange] /vote <y/n>[] to agree."
	var r4: Dictionary = state.source_net_server_vote_session_vote_state({}, 0, "u1", "1.1.1.1", "Ann", "Bob", "u9", 1, 5, ["u1", "u9"], 3600)
	proof["vote_message_required_three_at_five"] = r4.get("message") == "[lightgray]Ann[lightgray] has voted on kicking[orange] Bob[lightgray].[accent] (1/3)\n[lightgray]Type[orange] /vote <y/n>[] to agree."
	var r5: Dictionary = state.source_net_server_vote_session_vote_state({"u0": 1, "2.2.2.2": 1}, 1, "u1", "1.1.1.1", "Ann", "Bob", "u9", 1, 3, ["u0", "u1", "u9"], 3600)
	proof["vote_delegates_check_pass"] = r5.get("votes") == 2 and r5.get("passed") == true and r5.get("ops") == [["kick", "u9", "vote", 3600000]] and r5.get("currently_kicking_cleared") == true and r5.get("task_cancelled") == true
	var input_map: Dictionary = {"u0": 1, "2.2.2.2": 1}
	state.source_net_server_vote_session_vote_state(input_map, 1, "u1", "1.1.1.1", "Ann", "Bob", "u9", 1, 3, ["u0", "u1", "u9"], 3600)
	proof["vote_input_map_not_mutated"] = input_map == {"u0": 1, "2.2.2.2": 1}

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerVoteSessionVoteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
