extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var p0: Dictionary = {"con_present": true, "kicked": true, "has_connected": false, "name": "A", "plain_name": "A", "uuid": "u1", "death_timer": 1.0, "kicked_after_join": false}
	var r0: Dictionary = state.source_net_server_connect_confirm_state(p0, true, "hi", 60.0)
	proof["cc_kicked_returns_before_add"] = r0.get("ops").is_empty() and r0.get("throws") == false and p0.get("has_connected") == false
	var p1: Dictionary = {"con_present": false, "kicked": false, "has_connected": false, "name": "B", "plain_name": "B", "uuid": "u2", "death_timer": 1.0, "kicked_after_join": false}
	var r1: Dictionary = state.source_net_server_connect_confirm_state(p1, true, "hi", 60.0)
	proof["cc_null_con_throws_before_add"] = r1.get("ops").is_empty() and r1.get("throws") == true and r1.get("error") == "NullPointerException"
	var p2: Dictionary = {"con_present": true, "kicked": false, "has_connected": false, "name": "[red]Bob", "plain_name": "Bob", "uuid": "u3", "death_timer": 1.0, "kicked_after_join": false}
	var r2: Dictionary = state.source_net_server_connect_confirm_state(p2, true, "welcome", 60.0)
	proof["cc_full_connect_ops"] = r2.get("ops") == [["player_add"], ["fire_event", "PlayerConnectionConfirmed"], ["send_message", "[accent][red]Bob[accent] has connected."], ["info", "&lbBob&fi&lk has connected. &fi&lk[&lbu3&fi&lk]"], ["player_send_message", "welcome"], ["fire_event", "PlayerJoin"], ["player_update"]] and p2.get("has_connected") == true and p2.get("death_timer") == 60.0
	var p3: Dictionary = {"con_present": true, "kicked": false, "has_connected": true, "name": "D", "plain_name": "D", "uuid": "u4", "death_timer": 2.0, "kicked_after_join": false}
	var r3: Dictionary = state.source_net_server_connect_confirm_state(p3, true, "welcome", 60.0)
	proof["cc_already_connected_returns_after_confirm"] = r3.get("ops") == [["player_add"], ["fire_event", "PlayerConnectionConfirmed"]] and p3.get("death_timer") == 2.0
	var p4: Dictionary = {"con_present": true, "kicked": false, "has_connected": false, "name": "E", "plain_name": "E", "uuid": "u5", "death_timer": 0.0, "kicked_after_join": false}
	var r4: Dictionary = state.source_net_server_connect_confirm_state(p4, false, "OFF", 60.0)
	proof["cc_motd_off_case_insensitive"] = not r4.get("ops").has(["player_send_message", "OFF"])
	var p5: Dictionary = {"con_present": true, "kicked": false, "has_connected": false, "name": "F", "plain_name": "F", "uuid": "u6", "death_timer": 0.0, "kicked_after_join": false}
	var r5: Dictionary = state.source_net_server_connect_confirm_state(p5, false, "off ", 60.0)
	proof["cc_motd_sent"] = r5.get("ops").has(["player_send_message", "off "])
	var p6: Dictionary = {"con_present": true, "kicked": false, "has_connected": false, "name": "G", "plain_name": "G", "uuid": "u7", "death_timer": 3.0, "kicked_after_join": true}
	var r6: Dictionary = state.source_net_server_connect_confirm_state(p6, false, "off", 60.0)
	proof["cc_kicked_in_join_no_respawn"] = r6.get("ops").has(["fire_event", "PlayerJoin"]) and not r6.get("ops").has(["player_update"]) and p6.get("death_timer") == 3.0
	var p7: Dictionary = {"con_present": true, "kicked": false, "has_connected": false, "name": "H", "plain_name": "H", "uuid": "u8", "death_timer": 0.0, "kicked_after_join": false}
	var r7: Dictionary = state.source_net_server_connect_confirm_state(p7, false, "off", 60.0)
	proof["cc_show_messages_off"] = r7.get("ops") == [["player_add"], ["fire_event", "PlayerConnectionConfirmed"], ["fire_event", "PlayerJoin"], ["player_update"]]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerConnectConfirmProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
