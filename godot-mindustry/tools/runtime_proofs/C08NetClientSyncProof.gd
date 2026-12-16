extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var st0: Dictionary = {"last_sent": 4, "last_preview_plan_group": 2}
	var p0: Dictionary = {"dead": false, "x": 1.0, "y": 2.0, "boosting": true, "shooting": false, "chat_shown": true, "is_building": false, "selected_block": "wall", "selected_rotation": 1, "is_builder": true}
	var u0: Dictionary = {"id": 42, "x": 10.0, "y": 20.0, "aim_x": 11.0, "aim_y": 21.0, "rotation": 90.0, "is_mech": true, "base_rotation": 45.0, "vel_x": 0.5, "vel_y": -0.5, "mine_tile": "tile9", "plans": ["planA"]}
	var cam: Dictionary = {"x": 100.0, "y": 200.0, "width": 800.0, "height": 600.0}
	var r0: Dictionary = state.source_net_client_sync_state(st0, p0, u0, cam, [], true, false, false, 1234, 10)
	proof["ns_client_snapshot_args"] = r0.get("ops") == [["client_snapshot", 4, 42, false, 10.0, 20.0, 11.0, 21.0, 90.0, 45.0, 0.5, -0.5, "tile9", true, false, true, false, "wall", 1, ["planA"], 100.0, 200.0, 800.0, 600.0]]
	var p1: Dictionary = {"dead": true, "x": 3.0, "y": 4.0, "boosting": false, "shooting": true, "chat_shown": false, "is_building": true, "selected_block": null, "selected_rotation": 0, "is_builder": false}
	var st1: Dictionary = {"last_sent": 0, "last_preview_plan_group": 0}
	var r1: Dictionary = state.source_net_client_sync_state(st1, p1, null, cam, [], true, false, false, 1, 10)
	proof["ns_dead_uses_player_pos"] = r1.get("ops")[0][2] == -1 and r1.get("ops")[0][4] == 3.0 and r1.get("ops")[0][6] == 0.0 and r1.get("ops")[0][12] == null
	var st2: Dictionary = {"last_sent": 7, "last_preview_plan_group": 0}
	var r2: Dictionary = state.source_net_client_sync_state(st2, p0, null, cam, [], true, false, false, 1, 10)
	proof["ns_no_unit_not_dead_npe"] = r2.get("throws") == true and r2.get("ops").is_empty() and st2.get("last_sent") == 8
	proof["ns_last_sent_post_increment"] = st0.get("last_sent") == 5
	var st3: Dictionary = {"last_sent": 0, "last_preview_plan_group": 0}
	var r3: Dictionary = state.source_net_client_sync_state(st3, p0, u0, cam, [], false, true, false, 555, 10)
	proof["ns_ping_poll"] = r3.get("ops") == [["ping", 555]]
	var st4: Dictionary = {"last_sent": 0, "last_preview_plan_group": 2}
	var r4: Dictionary = state.source_net_client_sync_state(st4, p0, u0, cam, [], false, false, true, 1, 10)
	proof["ns_plans_empty_null"] = r4.get("ops") == [["client_plan_snapshot", 3, null]]
	var many: Array = []
	for i in range(76):
		many.append(i)
	var st5: Dictionary = {"last_sent": 0, "last_preview_plan_group": 0}
	var r5: Dictionary = state.source_net_client_sync_state(st5, p0, u0, cam, many, false, false, true, 1, 1000)
	proof["ns_plans_chunked_75"] = r5.get("ops").size() == 2 and r5.get("ops")[0][2].size() == 75 and r5.get("ops")[1][2] == [75]
	var st6: Dictionary = {"last_sent": 0, "last_preview_plan_group": 5}
	var r6: Dictionary = state.source_net_client_sync_state(st6, p0, u0, cam, [1, 2, 3], false, false, true, 1, 2)
	proof["ns_group_pre_increment_truncate"] = st6.get("last_preview_plan_group") == 6 and r6.get("ops") == [["client_plan_snapshot", 6, [1, 2]]]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientSyncProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
