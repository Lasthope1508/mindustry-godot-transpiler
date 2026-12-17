extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _player() -> Dictionary:
	return {"con": {"last_received_client_snapshot": 5, "last_received_client_time": 1000, "rejected_requests": []}, "dead": false, "is_builder": false, "unit": {"id": 7, "x": 0.0, "y": 0.0, "vel_x": 0.0, "vel_y": 0.0, "speed": 10.0, "flying": false, "type_flying": false, "can_boost": true, "is_mech": false, "plans": []}}


func _call(player: Dictionary, over: Dictionary = {}) -> Dictionary:
	var a := {"snapshot_id": 5, "unit_id": 7, "dead": false, "x": 0.0, "y": 0.0, "pointer_x": 1.0, "pointer_y": 2.0, "rotation": 90.0, "base_rotation": 45.0, "x_velocity": 0.0, "y_velocity": 0.0, "mining": null, "boosting": false, "shooting": false, "chatting": false, "building": false, "selected_block": null, "selected_rotation": 0, "plans": null, "context": {"now_millis": 1016}}
	for key in over:
		a[key] = over[key]
	return state.source_net_server_client_snapshot_state(player, a["snapshot_id"], a["unit_id"], a["dead"], a["x"], a["y"], a["pointer_x"], a["pointer_y"], a["rotation"], a["base_rotation"], a["x_velocity"], a["y_velocity"], a["mining"], a["boosting"], a["shooting"], a["chatting"], a["building"], a["selected_block"], a["selected_rotation"], a["plans"], 10.0, 20.0, 30.0, 40.0, a["context"])


func _ready() -> void:
	var proof: Dictionary = {}
	var no_con := _player()
	no_con["con"] = null
	var stale := _call(_player(), {"snapshot_id": 4})
	var equal := _call(_player(), {"snapshot_id": 5})
	proof["early_return"] = _call(no_con).get("returned_early") and stale.get("returned_early") and stale.get("ops").is_empty() and not equal.get("returned_early") and equal.get("player")["con"]["last_received_client_snapshot"] == 5
	var invalid := _call(_player(), {"x": NAN, "y": INF, "pointer_x": -INF, "rotation": NAN, "x_velocity": INF})
	proof["invalid_coords"] = invalid.get("player")["mouse_x"] == 0.0 and invalid.get("buffer") == [0.0, 0.0, 0.0] and invalid.get("player")["unit"]["vel_x"] == 0.0 and invalid.get("player")["con"]["view_width"] == 30.0
	var mech := _player()
	mech["unit"]["flying"] = true
	mech["unit"]["is_mech"] = true
	mech["unit"]["type_flying"] = true
	var gated := _call(mech, {"shooting": true, "boosting": true})
	var no_boost := _player()
	no_boost["unit"]["can_boost"] = false
	var gated2 := _call(no_boost, {"shooting": true, "boosting": true})
	var dead_player := _player()
	dead_player["dead"] = true
	dead_player["unit"]["flying"] = true
	dead_player["unit"]["is_mech"] = true
	var gated3 := _call(dead_player, {"shooting": true, "boosting": true, "x": 3.0, "y": 4.0})
	proof["mech_boost_gates"] = not gated.get("shooting") and not gated.get("boosting") and gated2.get("shooting") and not gated2.get("boosting") and gated3.get("shooting") and gated3.get("boosting") and gated3.get("player")["x"] == 3.0 and gated3.get("buffer").is_empty()
	var builder := _player()
	builder["is_builder"] = true
	builder["con"]["rejected_requests"] = [{"breaking": false, "x": 9, "y": 9}]
	var req := func(x: int, over: Dictionary = {}) -> Dictionary:
		var r := {"breaking": false, "x": x, "y": x, "block": "wall", "rotation": 1, "config": null, "tile_present": true, "tile_block": "air", "tile_team": "sharded", "block_rotate": false, "build_present": false, "build_rotation": 0, "allow_action": true}
		for key in over:
			r[key] = over[key]
		return r
	var plans: Array = [null, req.call(1, {"tile_present": false}), req.call(2, {"breaking": true}), req.call(3, {"tile_block": "wall"}), req.call(4, {"tile_block": "wall", "tile_team": "derelict"}), req.call(9), req.call(5, {"allow_action": false}), req.call(6, {"breaking": true, "tile_block": "wall"})]
	var built := _call(builder, {"building": true, "plans": plans})
	var added: Array = []
	for op in built.get("ops"):
		if op[0] == "plan_add_last":
			added.append(op[1])
	proof["builder_plans"] = built.get("ops")[0] == ["clear_building"] and built.get("ops")[1] == ["update_building", true] and added == [4, 6] and built.get("ops").has(["remove_queue_block", 5, 5, false]) and built.get("player")["con"]["rejected_requests"].is_empty() and built.get("player")["unit"]["plans"].size() == 2
	var ignored := _call(_player(), {"dead": true, "x": 50.0, "x_velocity": 3.0})
	var wrong_unit := _call(_player(), {"unit_id": 8, "x": 50.0})
	proof["position_ignore"] = ignored.get("ignore_position") and wrong_unit.get("ignore_position") and ignored.get("buffer") == [90.0, 0.0, 0.0] and ignored.get("player")["unit"]["vel_x"] == 0.0
	var moved := _call(_player(), {"x": 3.0, "y": 4.0, "x_velocity": 30.0, "y_velocity": 40.0})
	proof["move_limit_verify_off"] = moved.get("ops").has(["move", 3.0, 4.0]) and moved.get("player")["unit"]["x"] == 0.0 and moved.get("buffer") == [90.0, 3.0, 4.0] and moved.get("player")["unit"]["vel_x"] == 6.0 and moved.get("player")["unit"]["vel_y"] == 8.0
	var strict_ctx := {"now_millis": 1016, "strict": true, "headless": true, "correct_dist": 112.0}
	var corrected := _call(_player(), {"x": 200.0, "context": strict_ctx})
	var inside := _call(_player(), {"x": 10.0, "context": strict_ctx})
	var not_headless := _call(_player(), {"x": 112.0, "context": {"now_millis": 1016, "strict": true, "headless": false, "correct_dist": 112.0}})
	proof["verify_correction"] = corrected.get("verify_position") and corrected.get("ops").any(func(op): return op[0] == "set_position" and abs(op[1] - 10.56) < 0.001 and op[2] == 0.0) and not inside.get("ops").any(func(op): return op[0] == "set_position") and inside.get("player")["unit"]["x"] == 10.0 and not not_headless.get("verify_position") and not_headless.get("buffer") == [90.0, 112.0, 0.0]
	var mech2 := _player()
	mech2["unit"]["is_mech"] = true
	mech2["con"]["last_received_client_time"] = 0
	var buffered := _call(mech2, {"context": {"now_millis": 100000}})
	proof["sync_buffer"] = buffered.get("buffer") == [45.0, 90.0, 0.0, 0.0] and buffered.get("ops").has(["buffer_limit", 20]) and buffered.get("ops").has(["buffer_position", 0]) and buffered.get("ops").has(["buffer_flip"]) and buffered.get("player")["con"]["last_received_client_time"] == 100000
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerClientSnapshotProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
