extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# NetServer.VoteSession.checkPass() (N2753): passes when votes >=
	# votesRequired (sibling delegate); on pass the message is built in GD,
	# every player whose uuid equals the target uuid is kicked with
	# KickReason.vote for kickDuration * 1000 ms, currentlyKicking is
	# cleared and the task cancelled; below threshold nothing happens.
	var r0: Dictionary = state.source_net_server_vote_session_check_pass_state(1, 3, "Bob", "u9", ["u1", "u9"], 3600)
	proof["check_pass_below_threshold"] = r0.get("passed") == false and typeof(r0.get("passed")) == TYPE_BOOL
	var r1: Dictionary = state.source_net_server_vote_session_check_pass_state(2, 3, "Bob", "u9", ["u1", "u9"], 3600)
	proof["check_pass_at_threshold"] = r1.get("passed") == true
	proof["check_pass_message_exact_minutes"] = r1.get("message") == "[orange]Vote passed.[scarlet] Bob[orange] will be banned from the server for 60 minutes."
	var r2: Dictionary = state.source_net_server_vote_session_check_pass_state(3, 3, "Bob", "u9", ["u9", "u1", "u9"], 3600)
	proof["check_pass_kick_matching_uuid_duplicates"] = r2.get("ops") == [["kick", "u9", "vote", 3600000], ["kick", "u9", "vote", 3600000]]
	var r3: Dictionary = state.source_net_server_vote_session_check_pass_state(2, 3, "Bob", "u9", ["u9"], 90)
	proof["check_pass_kick_duration_ms"] = r3.get("ops") == [["kick", "u9", "vote", 90000]] and r3.get("message") == "[orange]Vote passed.[scarlet] Bob[orange] will be banned from the server for 1 minutes."
	proof["check_pass_clears_and_cancels"] = r1.get("currently_kicking_cleared") == true and r1.get("task_cancelled") == true
	proof["check_pass_fail_no_side_effects"] = r0.get("message") == null and r0.get("ops") == [] and r0.get("currently_kicking_cleared") == false and r0.get("task_cancelled") == false
	var r4: Dictionary = state.source_net_server_vote_session_check_pass_state(2, 5, "Bob", "u9", ["u1", "u9"], 3600)
	var r5: Dictionary = state.source_net_server_vote_session_check_pass_state(3, 5, "Bob", "u9", ["u1", "u9"], 3600)
	proof["check_pass_required_three_at_five"] = r4.get("passed") == false and r5.get("passed") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerVoteSessionCheckPassProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
