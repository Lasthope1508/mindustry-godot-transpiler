
extends Node

const state := preload("res://src/game/SourceUIState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"title": "@menu.title", "message": "@menu.msg", "options": [["@yes", "No"], ["Maybe"]], "bundle_texts": {"menu.title": "Menu", "menu.msg": "Pick one", "yes": "Yes!"}, "callback_present": true, "callback_throws": false, "event": "none", "event_option": -1, "show_throws": false}
	d.merge(over, true)
	return state.source_ui_show_menu_state(d["title"], d["message"], d["options"], d["bundle_texts"], d["callback_present"], d["callback_throws"], d["event"], d["event_option"], d["show_throws"])


func _op_names(r: Dictionary) -> Array:
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[0])
	return names


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["ops_order_close_on_back_show"] = _op_names(r1) == ["dialog_create", "set_fill_parent", "remove_child_title_table", "cont_add_title_table", "cont_row", "cont_image", "cont_row", "pane_consumer_begin", "pane_add_message", "set_alignment", "pane_row", "button_row_create", "button", "button", "button_row_create", "button", "cont_pane_add", "pane_grow_x", "close_on_back_registered", "show"] and r1.get("close_on_back_registered") == true and r1.get("shown") == true and r1.get("dialog").get("shown") == true and r1.get("hidden") == false and r1.get("option_count") == 3 and r1.get("bundle_lookups") == ["menu.title", "menu.msg", "yes"] and r1.get("callback_called") == false and r1.get("thrown_error") == null
	var r2 := _run({"title": null, "event": "button", "event_option": 0})
	proof["title_null_callee_before_close_on_back"] = r2.get("ops") == [] and r2.get("thrown_error") == "illegal_argument" and r2.get("thrown_stage") == "dialog_create" and r2.get("close_on_back_registered") == false and r2.get("shown") == false and r2.get("bundle_lookups") == [] and r2.get("callback_called") == false
	var r3a := _run({"options": null})
	var r3b := _run({"options": [["A"], null, ["B"]]})
	proof["options_null_row_null_before_show"] = r3a.get("thrown_error") == "null_pointer" and r3a.get("thrown_stage") == "options_for_each" and r3a.get("close_on_back_registered") == false and r3a.get("shown") == false and not _op_names(r3a).has("show") and r3b.get("thrown_stage") == "options_row_length" and r3b.get("buttons").size() == 1 and r3b.get("close_on_back_registered") == false and r3b.get("shown") == false
	var r4 := _run({"event": "button", "event_option": 2})
	proof["button_event_callback_before_hide"] = r4.get("ops")[-2] == ["callback_get", 2] and r4.get("ops")[-1] == ["hide"] and r4.get("callback_called") == true and r4.get("callback_option") == 2 and r4.get("hidden") == true and r4.get("shown") == false and r4.get("hide_posted") == false and r4.get("thrown_error") == null
	var r5a := _run({"event": "button", "event_option": 0, "callback_present": false})
	var r5b := _run({"event": "button", "event_option": 1, "callback_throws": true})
	proof["callback_null_throw_button_stays_shown"] = r5a.get("thrown_error") == "null_pointer" and r5a.get("thrown_stage") == "callback_get" and r5a.get("callback_called") == false and r5a.get("shown") == true and r5a.get("hidden") == false and not _op_names(r5a).has("hide") and r5b.get("thrown_error") == "callee_throw" and r5b.get("thrown_stage") == "callback_get" and r5b.get("callback_called") == true and r5b.get("callback_option") == 1 and r5b.get("shown") == true and r5b.get("hidden") == false
	var r6a := _run({"event": "escape"})
	var r6b := _run({"event": "back"})
	proof["escape_back_post_hide_before_callback_minus1"] = r6a.get("ops")[-2] == ["post_hide"] and r6a.get("ops")[-1] == ["callback_get", -1] and r6a.get("hide_posted") == true and r6a.get("hidden") == false and r6a.get("shown") == true and r6a.get("callback_called") == true and r6a.get("callback_option") == -1 and r6b.get("ops")[-2] == ["post_hide"] and r6b.get("ops")[-1] == ["callback_get", -1] and r6b.get("callback_option") == -1
	var r7a := _run({"event": "escape", "callback_present": false})
	var r7b := _run({"event": "back", "callback_throws": true})
	proof["callback_null_throw_back_hide_posted"] = r7a.get("ops")[-1] == ["post_hide"] and r7a.get("hide_posted") == true and r7a.get("thrown_error") == "null_pointer" and r7a.get("thrown_stage") == "callback_get" and r7a.get("callback_called") == false and r7b.get("ops")[-2] == ["post_hide"] and r7b.get("ops")[-1] == ["callback_get", -1] and r7b.get("hide_posted") == true and r7b.get("thrown_error") == "callee_throw" and r7b.get("callback_called") == true and r7b.get("callback_option") == -1
	var r8a := _run({"event": "enter"})
	var r8b := _run({"event": "button", "event_option": 0, "show_throws": true})
	var r8c := _run({"event": "button", "event_option": 99})
	proof["enter_noop_show_throw_after_close_on_back"] = r8a.get("ops")[-1] == ["show"] and r8a.get("shown") == true and r8a.get("callback_called") == false and r8a.get("thrown_error") == null and r8b.get("ops")[-2] == ["close_on_back_registered"] and r8b.get("ops")[-1] == ["show"] and r8b.get("close_on_back_registered") == true and r8b.get("shown") == false and r8b.get("thrown_error") == "callee_throw" and r8b.get("thrown_stage") == "show" and r8b.get("callback_called") == false and r8c.get("shown") == true and r8c.get("callback_called") == false and r8c.get("thrown_error") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08UI_SHOW_MENU_PROOF " + JSON.stringify(proof))
	get_tree().quit()
