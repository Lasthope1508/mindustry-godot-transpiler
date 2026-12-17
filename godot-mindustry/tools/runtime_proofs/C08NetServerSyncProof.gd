extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _player(name: String) -> Dictionary:
	return {"player": name, "is_local": false, "con_present": true, "con_connected": true, "sync_time": 0, "has_connected": true, "snapshot_throws": false, "last_preview_group": 0, "preview_plans": []}


func _call(players: Array, block_enabled: bool, block_poll: bool, block_throws: bool, health_poll: bool, changed: Array, plan_poll: bool, headless: bool) -> Dictionary:
	return state.source_net_server_sync_state(200, players, 1000, block_enabled, block_poll, block_throws, health_poll, changed, plan_poll, headless, ["lp"])


func _ready() -> void:
	var proof: Dictionary = {}
	var gone := _player("gone")
	gone["con_present"] = false
	var dropped := _player("dropped")
	dropped["con_connected"] = false
	var local := _player("local")
	local["is_local"] = true
	var r1 := _call([gone, dropped, local], false, false, false, false, [], false, true)
	proof["sync_disconnect"] = r1.get("ops") == [["on_disconnect", "gone", "disappeared"], ["on_disconnect", "dropped", "disappeared"]]
	var early := _player("early")
	early["sync_time"] = 900
	early["has_connected"] = false
	var due := _player("due")
	due["sync_time"] = 800
	var r2 := _call([early, due], false, false, false, false, [], false, true)
	proof["sync_interval_boundary"] = r2.get("ops") == [["write_entity_snapshot", "due"]] and r2.get("players")[1].get("sync_time") == 1000 and r2.get("players")[0].get("sync_time") == 900 and not r2.get("players")[0].get("has_connected_checked")
	var throwing := _player("throwing")
	throwing["snapshot_throws"] = true
	var after := _player("after")
	var r3 := _call([throwing, after], false, false, false, false, [], false, true)
	proof["sync_snapshot_throws_continues"] = r3.get("ops") == [["write_entity_snapshot", "throwing"], ["log_err"], ["write_entity_snapshot", "after"]]
	var r4 := _call([_player("p")], true, true, false, false, [], false, true)
	var r4b := _call([_player("p")], false, true, false, false, [], false, true)
	var r4c := _call([], true, true, false, false, [], false, true)
	proof["sync_block_gate"] = r4.get("ops").has(["write_block_snapshots"]) and not r4b.get("ops").has(["write_block_snapshots"]) and not r4b.get("block_poll_checked") and not r4c.get("block_sync_checked")
	var changed: Array = []
	for i in range(101):
		changed.append({"pos": i, "build_present": true, "health_bits": 1000 + i})
	changed.append({"pos": 999, "build_present": false, "health_bits": 0})
	var r5 := _call([_player("p")], false, false, false, true, changed, false, true)
	var health_ops: Array = []
	for op in r5.get("ops"):
		if op[0] == "build_health_update":
			health_ops.append(op)
	proof["sync_health_chunks"] = health_ops.size() == 2 and health_ops[0][1].size() == 200 and health_ops[1][1] == [100, 1100] and r5.get("build_health_cleared")
	var planner := _player("planner")
	planner["preview_plans"] = range(80)
	var empty_planner := _player("empty")
	empty_planner["last_preview_group"] = 7
	var r6 := _call([planner, empty_planner], false, false, false, false, [], true, false)
	proof["sync_plan_chunks"] = r6.get("ops").has(["preview_clear"]) and r6.get("ops").has(["get_synced_plans"]) and r6.get("ops").has(["truncate_preview_plans", 1000]) and r6.get("ops").has(["client_plan_snapshot_send", "planner", 1, range(75)]) and r6.get("ops").has(["client_plan_snapshot_send", "planner", 1, range(75, 80)]) and r6.get("ops").has(["client_plan_snapshot_send", "empty", 8, null])
	var r7 := _call([_player("p")], true, true, true, true, changed, true, true)
	proof["sync_block_throws_stops"] = r7.get("ops").has(["log_err"]) and not r7.get("health_poll_checked") and not r7.get("plan_poll_checked")
	var r8 := _call([_player("p")], false, false, false, false, [], false, true)
	proof["sync_polls_off"] = not r8.get("health_poll_checked") and r8.get("ops") == [["write_entity_snapshot", "p"]]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerSyncProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
