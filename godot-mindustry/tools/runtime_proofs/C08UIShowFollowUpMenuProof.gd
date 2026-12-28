
extends Node

const state := preload("res://src/game/SourceUIState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"menu_id": 7, "title": "@menu.title", "message": "@menu.msg", "options": [["@yes", "No"], ["Maybe"]], "bundle_texts": {"menu.title": "Menu", "menu.msg": "Pick one", "yes": "Yes!"}, "follow_up_menus": {7: "old_dialog", 9: "other_dialog"}, "callback_present": true, "callback_throws": false, "state_present": true, "is_game": false, "event": "none", "event_option": -1, "show_throws": false, "old_hide_throws": false}
	d.merge(over, true)
	return state.source_ui_show_follow_up_menu_state(d["menu_id"], d["title"], d["message"], d["options"], d["bundle_texts"], d["follow_up_menus"], d["callback_present"], d["callback_throws"], d["state_present"], d["is_game"], d["event"], d["event_option"], d["show_throws"], d["old_hide_throws"])


func _op_names(r: Dictionary) -> Array:
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[0])
	return names


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["ops_order_old_replaced_show_before_old_hide_put"] = _op_names(r1).slice(-5) == ["close_on_back_registered", "remove_old", "show_scene_null", "old_hide_null", "put"] and r1.get("old_present") == true and r1.get("old_dialog") == "old_dialog" and r1.get("shown") == true and r1.get("put_done") == true and r1.get("menus").get(7) == r1.get("dialog") and r1.get("menus").get(9) == "other_dialog" and r1.get("option_count") == 3 and r1.get("bundle_lookups") == ["menu.title", "menu.msg", "yes"] and r1.get("thrown_error") == null
	var r2a := _run({"title": null})
	var r2b := _run({"options": null})
	var r2c := _run({"options": [["A"], null]})
	proof["construction_throw_menus_untouched_old_kept"] = r2a.get("ops") == [] and r2a.get("thrown_error") == "illegal_argument" and r2a.get("menus").get(7) == "old_dialog" and r2a.get("close_on_back_registered") == false and r2a.get("put_done") == false and r2b.get("thrown_stage") == "options_for_each" and r2b.get("menus").get(7) == "old_dialog" and not _op_names(r2b).has("remove_old") and r2c.get("thrown_stage") == "options_row_length" and r2c.get("menus").get(7) == "old_dialog" and r2c.get("put_done") == false
	var r3 := _run({"menu_id": -3, "follow_up_menus": {9: "other_dialog"}})
	proof["no_old_else_show_put_negative_id"] = _op_names(r3).slice(-4) == ["close_on_back_registered", "remove_old", "show", "put"] and r3.get("old_present") == false and r3.get("old_dialog") == null and r3.get("shown") == true and r3.get("menus").get(-3) == r3.get("dialog") and r3.get("menus").get(9) == "other_dialog" and r3.get("put_done") == true
	var r4 := _run({"menu_id": 0, "follow_up_menus": {0: null}})
	proof["old_null_value_else_branch_overwritten"] = _op_names(r4).slice(-4) == ["close_on_back_registered", "remove_old", "show", "put"] and r4.get("old_present") == true and r4.get("old_dialog") == null and not _op_names(r4).has("old_hide_null") and r4.get("menus").get(0) == r4.get("dialog") and r4.get("thrown_error") == null
	var r5a := _run({"event": "button", "event_option": 2, "is_game": false})
	var r5b := _run({"event": "button", "event_option": 2, "is_game": true})
	proof["button_callback_then_hide_only_not_in_game"] = r5a.get("ops")[-2] == ["callback_get", 2] and r5a.get("ops")[-1] == ["hide"] and r5a.get("hidden") == true and r5a.get("shown") == false and r5b.get("ops")[-1] == ["callback_get", 2] and r5b.get("callback_called") == true and r5b.get("hidden") == false and r5b.get("shown") == true and not _op_names(r5b).has("hide")
	var r6a := _run({"event": "button", "event_option": 0, "callback_present": false})
	var r6b := _run({"event": "button", "event_option": 1, "callback_throws": true})
	var r6c := _run({"event": "button", "event_option": 0, "state_present": false})
	proof["button_callback_null_throw_state_null_stays_shown"] = r6a.get("thrown_error") == "null_pointer" and r6a.get("thrown_stage") == "callback_get" and r6a.get("shown") == true and r6a.get("hidden") == false and r6b.get("thrown_error") == "callee_throw" and r6b.get("callback_called") == true and r6b.get("shown") == true and r6c.get("ops")[-1] == ["callback_get", 0] and r6c.get("thrown_error") == "null_pointer" and r6c.get("thrown_stage") == "state_is_game" and r6c.get("shown") == true and r6c.get("hidden") == false
	var r7a := _run({"event": "escape"})
	var r7b := _run({"event": "back", "callback_present": false})
	var r7c := _run({"event": "escape", "callback_throws": true})
	proof["escape_back_post_hide_remove_before_callback_minus1"] = r7a.get("ops").slice(-3) == [["post_hide"], ["remove", 7], ["callback_get", -1]] and r7a.get("hide_posted") == true and r7a.get("shown") == true and r7a.get("hidden") == false and not r7a.get("menus").has(7) and r7a.get("menus").get(9) == "other_dialog" and r7b.get("ops").slice(-2) == [["post_hide"], ["remove", 7]] and r7b.get("thrown_error") == "null_pointer" and r7b.get("callback_called") == false and not r7b.get("menus").has(7) and r7c.get("thrown_error") == "callee_throw" and r7c.get("callback_option") == -1 and not r7c.get("menus").has(7)
	var r8a := _run({"show_throws": true})
	var r8b := _run({"old_hide_throws": true})
	var r8c := _run({"event": "enter"})
	var r8d := _run({"event": "button", "event_option": 99})
	proof["show_throw_old_hide_throw_put_skipped_enter_noop"] = _op_names(r8a).slice(-3) == ["close_on_back_registered", "remove_old", "show_scene_null"] and r8a.get("thrown_stage") == "show" and r8a.get("shown") == false and r8a.get("put_done") == false and not r8a.get("menus").has(7) and _op_names(r8b).slice(-2) == ["show_scene_null", "old_hide_null"] and r8b.get("thrown_stage") == "old_hide" and r8b.get("shown") == true and r8b.get("put_done") == false and not r8b.get("menus").has(7) and r8c.get("ops")[-1] == ["put", 7] and r8c.get("callback_called") == false and r8c.get("shown") == true and r8d.get("callback_called") == false and r8d.get("shown") == true and r8d.get("thrown_error") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08UI_SHOW_FOLLOW_UP_MENU_PROOF " + JSON.stringify(proof))
	get_tree().quit()
