extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var build := {"token": "b"}
	var n: Dictionary = state.source_net_server_sync_building_state(null, 42, 7)
	proof["null_no_sync"] = n.get("synced") == false
	proof["null_no_ops"] = n.get("ops").is_empty()
	var r: Dictionary = state.source_net_server_sync_building_state(build, 42, 7)
	var ops: Array = r.get("ops")
	proof["reset_first"] = r.get("synced") == true and ops[0] == ["sync_stream_reset"]
	proof["write_pos_id"] = ops[1] == ["write_int", 42] and ops[2] == ["write_short", 7]
	proof["write_sync"] = ops[3] == ["write_sync", build]
	proof["snapshot_count_one"] = ops[4] == ["block_snapshot", 1]
	proof["final_reset"] = ops[5] == ["sync_stream_reset"] and ops.size() == 6
	proof["build_identity"] = is_same(r.get("build"), build)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerSyncBuildingProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
