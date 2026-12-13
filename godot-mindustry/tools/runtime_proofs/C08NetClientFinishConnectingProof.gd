extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var s1: Dictionary = {"connecting": true, "last_snapshot_timestamp": 5, "quiet": true}
	var r1: Dictionary = state.source_net_client_finish_connecting_state(s1, 987654)
	proof["ops_order"] = r1.get("ops")[0][0] == "set_state_playing" and r1.get("ops")[1][0] == "join_hide" and r1.get("ops")[2][0] == "set_client_loaded" and r1.get("ops")[5][0] == "post_loadfrag_hide"
	proof["connecting_cleared"] = r1.get("connecting") == false and s1.get("connecting") == false
	proof["timestamp_stored"] = r1.get("last_snapshot_timestamp") == 987654 and s1.get("last_snapshot_timestamp") == 987654
	proof["client_loaded_true"] = r1.get("ops")[2][1] == true
	proof["run_task_40"] = r1.get("ops")[4][0] == "run_task" and r1.get("ops")[4][1] == 40.0 and r1.get("ops")[4][2] == "update_rpc"
	proof["posts_order"] = r1.get("ops")[3][0] == "post_connect_confirm" and r1.get("ops")[5][0] == "post_loadfrag_hide" and r1.get("ops").size() == 6
	proof["state_identity"] = is_same(r1.get("state"), s1)
	proof["other_fields_kept"] = s1.get("quiet") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientFinishConnectingProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
