extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var s0 := {"modified": true, "banned_names": []}
	var r0 := state.source_administration_load_state(s0, {}, [])
	proof["loaded_true_and_defaults"] = r0.get("loaded") == true and r0.get("player_info") == {} and r0.get("kicked_ips") == {} and r0.get("banned_ips") == [] and r0.get("whitelist") == [] and r0.get("subnet_bans") == [] and r0.get("banned_names") == []
	var s1 := {"player_info": {"stale": 1}, "banned_ips": ["old"], "banned_names": [{"pattern": "pre", "flags": 2}]}
	var settings := {"player-data": {"a": {"id": "a"}}, "ip-kicks": {"1.1.1.1": 99}, "ip-bans": ["2.2.2.2"], "whitelist-ids": ["w1"], "banned-subnets": ["3.3."], "banned-names": ["bad[", "griefer", "also.*"]}
	var r1 := state.source_administration_load_state(s1, settings, [false, true, true])
	proof["fields_overwritten"] = r1.get("player_info") == {"a": {"id": "a"}} and r1.get("kicked_ips") == {"1.1.1.1": 99} and r1.get("banned_ips") == ["2.2.2.2"] and r1.get("whitelist") == ["w1"] and r1.get("subnet_bans") == ["3.3."]
	proof["ops_order_pinned"] = r1.get("ops") == [["get_json", "player-data"], ["get_json", "ip-kicks"], ["get_json", "ip-bans"], ["get_json", "whitelist-ids"], ["get_json", "banned-subnets"], ["get_json", "banned-names"]]
	proof["bad_regex_swallowed"] = r1.get("banned_names").size() == 3 and r1.get("banned_names")[1] == {"pattern": "griefer", "flags": 2} and r1.get("banned_names")[2] == {"pattern": "also.*", "flags": 2}
	proof["appends_without_clearing"] = r1.get("banned_names")[0] == {"pattern": "pre", "flags": 2}
	proof["modified_untouched"] = r0.get("modified") == true and s0.get("modified") == true
	var r2 := state.source_administration_load_state({"banned_names": [{"pattern": "x", "flags": 2}]}, {"banned-names": []}, [])
	proof["empty_regex_list"] = r2.get("banned_names") == [{"pattern": "x", "flags": 2}] and r2.get("loaded") == true
	proof["returns_same_state"] = is_same(r1.get("state"), s1)
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_ADMINISTRATION_LOAD_PROOF " + JSON.stringify(proof))
	get_tree().quit()
