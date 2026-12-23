extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_administration_ban_player_state("uuid-a", true, true, "1.2.3.4", false)
	proof["id_ban_short_circuits"] = r0.get("banned") == true and r0.get("ip_leg_evaluated") == false and r0.get("ops") == [["ban_player_id", "uuid-a"]]
	var r1 := state.source_administration_ban_player_state("uuid-a", false, true, "1.2.3.4", true)
	proof["id_false_ip_true"] = r1.get("banned") == true and r1.get("ip_leg_evaluated") == true and r1.get("info_created") == false
	var r2 := state.source_administration_ban_player_state("uuid-b", false, true, "5.6.7.8", false)
	proof["both_false"] = r2.get("banned") == false and r2.get("ops") == [["ban_player_id", "uuid-b"], ["get_info", "uuid-b"], ["ban_player_ip", "5.6.7.8"]]
	var r3 := state.source_administration_ban_player_state("uuid-c", false, false, null, true)
	proof["absent_info_unknown_ip"] = r3.get("info_created") == true and r3.get("ops")[2] == ["ban_player_ip", "<unknown>"] and r3.get("banned") == true
	var r4 := state.source_administration_ban_player_state("uuid-c", false, false, "9.9.9.9", false)
	proof["absent_info_ip_false"] = r4.get("banned") == false and r4.get("ops")[2][1] == "<unknown>"
	var r5 := state.source_administration_ban_player_state("uuid-d", false, true, "<unknown>", true)
	proof["present_info_last_ip"] = r5.get("info_created") == false and r5.get("ops")[2] == ["ban_player_ip", "<unknown>"]
	proof["ops_order_pinned"] = r1.get("ops") == [["ban_player_id", "uuid-a"], ["get_info", "uuid-a"], ["ban_player_ip", "1.2.3.4"]]
	var r7 := state.source_administration_ban_player_state("", true, false, null, true)
	proof["uuid_passthrough"] = r7.get("ops") == [["ban_player_id", ""]] and r7.get("info_created") == false
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_ADMINISTRATION_BAN_PLAYER_PROOF " + JSON.stringify(proof))
	get_tree().quit()
