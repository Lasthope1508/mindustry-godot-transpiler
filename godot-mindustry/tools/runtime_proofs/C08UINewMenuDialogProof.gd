
extends Node

const state := preload("res://src/game/SourceUIState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"title": "@menu.title", "message": "@menu.msg", "options": [["@yes", "No"], ["Maybe"]], "bundle_texts": {"menu.title": "Menu", "menu.msg": "Pick one", "yes": "Yes!"}, "listener_present": true, "listener_throws": false, "event_option": -1}
	d.merge(over, true)
	return state.source_ui_new_menu_dialog_state(d["title"], d["message"], d["options"], d["bundle_texts"], d["listener_present"], d["listener_throws"], d["event_option"])


func _op_names(r: Dictionary) -> Array:
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[0])
	return names


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["ops_order_frame_pane_buttons_no_show"] = _op_names(r1) == ["dialog_create", "set_fill_parent", "remove_child_title_table", "cont_add_title_table", "cont_row", "cont_image", "cont_row", "pane_consumer_begin", "pane_add_message", "set_alignment", "pane_row", "button_row_create", "button", "button", "button_row_create", "button", "cont_pane_add", "pane_grow_x"] and r1.get("ops")[5] == ["cont_image", 400.0, 2, 2, 4.0, "ffd37f", true] and r1.get("fill_parent") == true and r1.get("title_table_width") == 400.0 and r1.get("message_width") == 400.0 and r1.get("label_align") == 1 and r1.get("line_align") == 1 and r1.get("pane_added") == true and r1.get("pane_grow_x") == true and r1.get("shown") == false and r1.get("returned") == true and r1.get("option_count") == 3 and r1.get("buttons")[0] == {"option": 0, "row": 0, "col": 0, "text": "@yes", "display": "Yes!", "width": 196, "height": 50, "pad": 4} and r1.get("buttons")[2].get("width") == 400 and r1.get("dialog").get("shown") == false and r1.get("thrown_error") == null
	var r2 := _run({"title": null, "event_option": 0})
	proof["title_null_illegal_argument_before_ops"] = r2.get("ops") == [] and r2.get("thrown_error") == "illegal_argument" and r2.get("thrown_stage") == "dialog_create" and r2.get("returned") == false and r2.get("bundle_lookups") == [] and r2.get("buttons") == [] and r2.get("listener_called") == false
	var r3a := _run({"options": null})
	var r3b := _run({"options": [["A"], null, ["B"]]})
	proof["options_null_npe_after_message_no_pane_add"] = _op_names(r3a) == ["dialog_create", "set_fill_parent", "remove_child_title_table", "cont_add_title_table", "cont_row", "cont_image", "cont_row", "pane_consumer_begin", "pane_add_message", "set_alignment", "pane_row"] and r3a.get("thrown_error") == "null_pointer" and r3a.get("thrown_stage") == "options_for_each" and r3a.get("pane_added") == false and r3a.get("pane_grow_x") == false and r3a.get("returned") == false and r3a.get("message_display") == "Pick one" and r3a.get("bundle_lookups") == ["menu.title", "menu.msg"] and r3b.get("thrown_stage") == "options_row_length" and r3b.get("buttons").size() == 1 and r3b.get("option_count") == 1 and r3b.get("pane_added") == false and r3b.get("returned") == false
	var r4a := _run({"options": [[], [null, "A", null, "B"], [null]], "message": null})
	proof["empty_row_null_cell_option_numbering"] = r4a.get("option_count") == 2 and r4a.get("buttons")[0].get("option") == 0 and r4a.get("buttons")[0].get("col") == 1 and r4a.get("buttons")[0].get("width") == 94 and r4a.get("buttons")[1].get("option") == 1 and r4a.get("buttons")[1].get("col") == 3 and r4a.get("rows")[0].get("length") == 0 and r4a.get("rows")[0].get("full_width") == null and r4a.get("rows")[2].get("button_count") == 0 and r4a.get("rows")[2].get("width") == 400 and r4a.get("message_display") == "" and _op_names(r4a).has("row_skip_empty") and _op_names(r4a).count("cell_skip_null") == 3 and r4a.get("returned") == true
	var big: Array = []
	for i in range(60):
		big.append("o" + str(i))
	var r5a := _run({"options": [["a", "b", "c", "d", "e", "f", "g"]]})
	var r5b := _run({"options": [big]})
	var r5c := _run({"options": [["a", "b", "c", "d", "e", "f", null]]})
	proof["width_math_last_width_negative_len"] = r5a.get("rows")[0] == {"row": 0, "length": 7, "full_width": 352, "width": 50, "last_width": 52, "button_count": 7} and r5a.get("buttons")[6].get("width") == 52 and r5b.get("rows")[0].get("full_width") == -72 and r5b.get("rows")[0].get("width") == -1 and r5b.get("rows")[0].get("last_width") == -13 and r5b.get("buttons")[0].get("width") == -1 and r5b.get("buttons")[59].get("width") == -13 and r5c.get("buttons").size() == 6 and r5c.get("buttons")[5].get("width") == 50
	var r6 := _run({"title": "@", "message": "$missing", "options": [["@ok", "plain", ""]], "bundle_texts": {"ok": "OK"}})
	proof["bundle_lookups_title_message_buttons"] = r6.get("bundle_lookups") == ["", "missing", "ok"] and r6.get("title_display") == "@" and r6.get("message_display") == "$missing" and r6.get("buttons")[0].get("display") == "OK" and r6.get("buttons")[1].get("display") == "plain" and r6.get("buttons")[2].get("display") == ""
	var r7 := _run({"event_option": 2})
	proof["button_event_listener_option_dialog"] = r7.get("ops")[-1] == ["listener_get", 2, "dialog"] and r7.get("listener_called") == true and r7.get("listener_option") == 2 and r7.get("shown") == false and r7.get("returned") == true and r7.get("thrown_error") == null
	var r8a := _run({"event_option": 0, "listener_present": false})
	var r8b := _run({"event_option": 1, "listener_throws": true})
	proof["listener_null_throw_after_construction"] = r8a.get("thrown_error") == "null_pointer" and r8a.get("thrown_stage") == "listener_get" and r8a.get("listener_called") == false and r8a.get("returned") == true and r8a.get("buttons").size() == 3 and r8b.get("thrown_error") == "callee_throw" and r8b.get("thrown_stage") == "listener_get" and r8b.get("listener_called") == true and r8b.get("listener_option") == 1 and r8b.get("shown") == false
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08UI_NEW_MENU_DIALOG_PROOF " + JSON.stringify(proof))
	get_tree().quit()
