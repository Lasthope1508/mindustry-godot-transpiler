
extends Node

const state := preload("res://src/game/SourceUIState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"bundle_values": {"unit.billions": "B", "unit.millions": "M", "unit.thousands": "K"}, "bundle_throws_at": null, "construction_throws_at": null, "prior_follow_up_menu_ids": [7, 9], "scene_present": true, "group_config_throws_at": null, "scene_add_throws_at": null, "build_throws_at": null, "invoke_visible": false, "is_menu": true, "is_game": false}
	d.merge(over, true)
	return state.source_ui_init_state(d["bundle_values"], d["bundle_throws_at"], d["construction_throws_at"], d["prior_follow_up_menu_ids"], d["scene_present"], d["group_config_throws_at"], d["scene_add_throws_at"], d["build_throws_at"], d["invoke_visible"], d["is_menu"], d["is_game"])


func _op_names(r: Dictionary) -> Array:
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[0])
	return names


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["full_order_construction_and_builds"] = r1.get("billions") == "B" and r1.get("millions") == "M" and r1.get("thousands") == "K" and r1.get("constructed").size() == 39 and r1.get("constructed").slice(0, 4) == ["menuGroup", "hudGroup", "menufrag", "hudfrag"] and r1.get("constructed").slice(-4) == ["fullText", "campaignComplete", "campaignRules", "followUpMenus"] and r1.get("follow_up_menus_overwritten") == true and r1.get("follow_up_menu_ids") == [] and r1.get("scene_root_read") == true and r1.get("menu_group") == {"fill_parent": true, "touchable": "childrenOnly", "visible_lambda": "isMenu"} and r1.get("hud_group") == {"fill_parent": true, "touchable": "childrenOnly", "visible_lambda": "isGame"} and r1.get("scene_added") == ["menuGroup", "hudGroup"] and r1.get("builds") == [["hudfrag", "hudGroup"], ["menufrag", "menuGroup"], ["chatfrag", "hudGroup"], ["minimapfrag", "hudGroup"], ["listfrag", "hudGroup"], ["consolefrag", "hudGroup"], ["loadfrag", "root"], ["fadeIn", "root"]] and r1.get("hints_built") == false and r1.get("thrown_error") == null and _op_names(r1).slice(0, 3) == ["bundle_get", "bundle_get", "bundle_get"]
	var r2a := _run({"bundle_values": {"unit.billions": "B"}})
	var r2b := _run({"bundle_throws_at": "unit.millions"})
	proof["bundle_missing_and_throw"] = r2a.get("millions") == "???unit.millions???" and r2a.get("thousands") == "???unit.thousands???" and r2a.get("thrown_error") == null and r2b.get("thrown_stage") == "bundle_get_unit_millions" and r2b.get("billions") == "B" and r2b.get("millions") == null and r2b.get("constructed") == []
	var r3a := _run({"construction_throws_at": "chatfrag"})
	var r3b := _run({"construction_throws_at": "followUpMenus"})
	proof["construction_throw_stops_later"] = r3a.get("thrown_stage") == "construct_chatfrag" and r3a.get("constructed") == ["menuGroup", "hudGroup", "menufrag", "hudfrag", "hints"] and r3a.get("scene_root_read") == false and r3b.get("thrown_stage") == "construct_followUpMenus" and r3b.get("constructed").size() == 38 and r3b.get("follow_up_menus_overwritten") == false and r3b.get("follow_up_menu_ids") == [7, 9]
	var r4 := _run({"scene_present": false, "invoke_visible": true})
	proof["scene_null_after_construction"] = r4.get("thrown_stage") == "scene_root" and r4.get("thrown_error") == "NullPointerException" and r4.get("constructed").size() == 39 and r4.get("follow_up_menus_overwritten") == true and r4.get("menu_group") == {} and r4.get("scene_added") == [] and r4.get("builds") == [] and r4.get("menu_visible") == null
	var r5a := _run({"group_config_throws_at": "hudGroup_visible"})
	var r5b := _run({"scene_add_throws_at": "hudGroup"})
	proof["group_config_and_scene_add_throws"] = r5a.get("thrown_stage") == "group_config_hudGroup_visible" and r5a.get("menu_group").get("visible_lambda") == "isMenu" and r5a.get("hud_group") == {"fill_parent": true, "touchable": "childrenOnly"} and r5a.get("scene_added") == [] and r5b.get("thrown_stage") == "scene_add_hudGroup" and r5b.get("scene_added") == ["menuGroup"] and r5b.get("builds") == []
	var r6a := _run({"build_throws_at": "minimapfrag"})
	var r6b := _run({"build_throws_at": "fadeIn"})
	proof["build_throw_stops_later_hints_never"] = r6a.get("thrown_stage") == "build_minimapfrag" and r6a.get("builds") == [["hudfrag", "hudGroup"], ["menufrag", "menuGroup"], ["chatfrag", "hudGroup"]] and r6a.get("hints_built") == false and r6b.get("thrown_stage") == "build_fadeIn" and r6b.get("builds").size() == 7 and r6b.get("hints_built") == false
	var r7a := _run({"invoke_visible": true, "is_menu": true, "is_game": false})
	var r7b := _run({"invoke_visible": true, "is_menu": false, "is_game": true, "build_throws_at": "hudfrag"})
	proof["visible_lambdas_menu_game"] = r7a.get("menu_visible") == true and r7a.get("hud_visible") == false and r7a.get("ops").slice(-2) == [["visible_menu_lambda", true], ["visible_hud_lambda", false]] and r7b.get("menu_visible") == false and r7b.get("hud_visible") == true and r7b.get("thrown_stage") == "build_hudfrag"
	var r8a := _run({"scene_present": false, "invoke_visible": true})
	var r8b := _run({"group_config_throws_at": "menuGroup_visible", "invoke_visible": true})
	proof["visible_unregistered_never_fire"] = r8a.get("menu_visible") == null and r8a.get("hud_visible") == null and not _op_names(r8a).has("visible_menu_lambda") and r8b.get("menu_visible") == null and r8b.get("hud_visible") == null and not _op_names(r8b).has("visible_hud_lambda")
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08UI_INIT_PROOF " + JSON.stringify(proof))
	get_tree().quit()
