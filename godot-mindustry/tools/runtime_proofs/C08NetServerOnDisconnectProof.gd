extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var p0: Dictionary = {"con_present": false, "has_disconnected": false, "has_connected": true, "name": "A", "plain_name": "A", "uuid": "u1", "id": 7, "unit_present": true, "unit": "unit0", "unit_spawned_by_core": true, "unit_dead": false}
	var r0: Dictionary = state.source_net_server_on_disconnect_state(p0, "quit", true)
	proof["od_null_con_removes_only"] = r0.get("ops") == [["player_remove"]] and p0.get("has_disconnected") == false and r0.get("message") == null
	var p1: Dictionary = {"con_present": true, "has_disconnected": false, "has_connected": true, "name": "[red]Bob", "plain_name": "Bob", "uuid": "u2", "id": 9, "unit_present": true, "unit": "unit1", "unit_spawned_by_core": true, "unit_dead": false}
	var r1: Dictionary = state.source_net_server_on_disconnect_state(p1, "timeout", true)
	proof["od_full_disconnect_ops"] = r1.get("ops") == [["fire_event", "PlayerLeave"], ["send_message", "[accent][red]Bob[accent] has disconnected."], ["player_disconnect", 9], ["info", "&lbBob&fi&lk has disconnected. [&lbu2&fi&lk] (timeout)"], ["unit_despawn", "unit1"], ["player_remove"]] and p1.get("has_disconnected") == true
	proof["od_message_format_exact"] = r1.get("message") == "&lbBob&fi&lk has disconnected. [&lbu2&fi&lk] (timeout)"
	var p2: Dictionary = {"con_present": true, "has_disconnected": true, "has_connected": true, "name": "C", "plain_name": "C", "uuid": "u3", "id": 3, "unit_present": true, "unit": "unit2", "unit_spawned_by_core": true, "unit_dead": false}
	var r2: Dictionary = state.source_net_server_on_disconnect_state(p2, "again", true)
	proof["od_already_disconnected_skips_event"] = r2.get("ops") == [["unit_despawn", "unit2"], ["player_remove"]] and r2.get("message") == null
	var p3: Dictionary = {"con_present": true, "has_disconnected": false, "has_connected": true, "name": "D", "plain_name": "D", "uuid": "u4", "id": 4, "unit_present": false, "unit": null, "unit_spawned_by_core": false, "unit_dead": false}
	var r3: Dictionary = state.source_net_server_on_disconnect_state(p3, "bye", false)
	proof["od_show_messages_off"] = r3.get("ops") == [["fire_event", "PlayerLeave"], ["player_disconnect", 4], ["player_remove"]] and r3.get("message") == "&lbD&fi&lk has disconnected. [&lbu4&fi&lk] (bye)"
	var p4: Dictionary = {"con_present": true, "has_disconnected": false, "has_connected": false, "name": "E", "plain_name": "E", "uuid": "u5", "id": 5, "unit_present": true, "unit": "unit4", "unit_spawned_by_core": true, "unit_dead": true}
	var r4: Dictionary = state.source_net_server_on_disconnect_state(p4, "x", true)
	proof["od_dead_unit_no_despawn"] = r4.get("ops") == [["info", "&lbE&fi&lk has disconnected. [&lbu5&fi&lk] (x)"], ["player_remove"]]
	var p5: Dictionary = {"con_present": true, "has_disconnected": false, "has_connected": false, "name": "F", "plain_name": "F", "uuid": "u6", "id": 6, "unit_present": true, "unit": "unit5", "unit_spawned_by_core": false, "unit_dead": false}
	var r5: Dictionary = state.source_net_server_on_disconnect_state(p5, "y", true)
	proof["od_not_spawned_by_core_no_despawn"] = not r5.get("ops").has(["unit_despawn", "unit5"]) and r5.get("ops").has(["player_remove"])
	var p6: Dictionary = {"con_present": true, "has_disconnected": false, "has_connected": false, "name": "G", "plain_name": "G", "uuid": "u7", "id": 8, "unit_present": false, "unit": null, "unit_spawned_by_core": true, "unit_dead": false}
	var r6: Dictionary = state.source_net_server_on_disconnect_state(p6, "z", false)
	proof["od_no_unit_still_removes"] = r6.get("ops") == [["player_remove"]] and p6.get("has_disconnected") == true
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerOnDisconnectProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
