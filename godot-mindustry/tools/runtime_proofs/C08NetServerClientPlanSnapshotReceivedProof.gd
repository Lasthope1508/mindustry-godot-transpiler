extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var player: Dictionary = {"id": 5}
	var plans: Dictionary = {"count": 3}
	var r1: Dictionary = state.source_net_server_client_plan_snapshot_received_state(player, 7, plans)
	proof["handled_dispatch"] = r1.get("handled") == true
	var rr: Dictionary = state.source_net_server_client_plan_snapshot_state(player, 7, plans)
	proof["matches_snapshot"] = r1.get("handled") == rr.get("handled") and r1.get("group_id") == rr.get("group_id") and is_same(r1.get("player"), rr.get("player")) and is_same(r1.get("plans"), rr.get("plans"))
	var r2: Dictionary = state.source_net_server_client_plan_snapshot_received_state(null, 7, plans)
	proof["null_player_returns"] = r2.get("handled") == false and r2.get("player") == null
	var r3: Dictionary = state.source_net_server_client_plan_snapshot_received_state(player, 7, null)
	proof["null_plans_still_handled"] = r3.get("handled") == true and r3.get("plans") == null
	proof["player_identity"] = is_same(r1.get("player"), player)
	proof["plans_identity"] = is_same(r1.get("plans"), plans)
	proof["group_id_kept"] = r1.get("group_id") == 7
	var r4: Dictionary = state.source_net_server_client_plan_snapshot_received_state(player, -2, plans)
	proof["negative_group"] = r4.get("handled") == true and r4.get("group_id") == -2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerClientPlanSnapshotReceivedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
