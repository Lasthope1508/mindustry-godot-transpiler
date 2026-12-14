extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var player := {"token": "p"}
	var con := {"token": "c"}
	var build := {"token": "b"}
	var n: Dictionary = state.source_net_server_request_block_snapshot_state(player, con, 42, null, 42, 7, 1, 1)
	proof["null_no_send"] = n.get("sent") == false and n.get("ops").is_empty()
	proof["null_team_not_evaluated"] = n.get("team_evaluated") == false
	var other: Dictionary = state.source_net_server_request_block_snapshot_state(player, con, 42, build, 42, 7, 2, 1)
	proof["other_team_no_send"] = other.get("sent") == false and other.get("team_evaluated") == true and other.get("ops").is_empty()
	var r: Dictionary = state.source_net_server_request_block_snapshot_state(player, con, 42, build, 42, 7, 1, 1)
	var ops: Array = r.get("ops")
	proof["same_team_sent"] = r.get("sent") == true and r.get("team_evaluated") == true
	proof["stream_sequence"] = ops[0] == ["sync_stream_reset"] and ops[1] == ["write_int", 42] and ops[2] == ["write_short", 7] and ops[3] == ["write_sync", build]
	proof["snapshot_to_con"] = ops[4] == ["block_snapshot", con, 1]
	proof["final_reset"] = ops[5] == ["sync_stream_reset"] and ops.size() == 6
	proof["identity"] = is_same(r.get("player"), player) and is_same(r.get("con"), con) and is_same(r.get("build"), build)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerRequestBlockSnapshotProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
