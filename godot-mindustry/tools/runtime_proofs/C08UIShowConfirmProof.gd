extends Node

const state := preload("res://src/game/SourceUIState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"title": "@confirm", "text": "are you sure", "bundle_texts": {"confirm": "Confirm", "cancel": "Cancel!", "ok": "OK!", "dollar.key": "Dollar"}, "mobile": false, "hide_present": false, "hide_result": false, "hide_throws": false, "confirmed_present": true, "confirmed_throws": false, "event": "none", "show_throws": false}
	d.merge(over, true)
	return state.source_ui_show_confirm_state(d["title"], d["text"], d["bundle_texts"], d["mobile"], d["hide_present"], d["hide_result"], d["hide_throws"], d["confirmed_present"], d["confirmed_throws"], d["event"], d["show_throws"])


func _op_names(r: Dictionary) -> Array:
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[0])
	return names


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["ops_order_base_dialog_before_show"] = _op_names(r1) == ["base_dialog_create", "set_fill_parent", "title_set_alignment", "title_table_row", "title_image", "hidden_listener", "shown_listener", "cont_add_text", "set_alignment", "buttons_defaults", "set_fill_parent", "buttons_button", "buttons_button", "key_down", "key_down", "key_down", "show"] and r1.get("ops")[1] == ["set_fill_parent", true] and r1.get("ops")[10] == ["set_fill_parent", false] and r1.get("fill_parent") == false and r1.get("fill_parent_ctor") == true and r1.get("title_align") == 1 and r1.get("title_image_color") == "ffd37f" and r1.get("title_image_height") == 3.0 and r1.get("title_image_pad") == 4.0 and r1.get("should_pause") == false and r1.get("hidden_listener_registered") == true and r1.get("shown_listener_registered") == true and r1.get("buttons_default_size") == [200, 54] and r1.get("buttons_default_pad") == 2 and r1.get("title_display") == "Confirm" and r1.get("cancel_display") == "Cancel!" and r1.get("ok_display") == "OK!" and r1.get("bundle_lookups") == ["confirm", "cancel", "ok"] and r1.get("shown") == true and r1.get("dialog").get("shown") == true and r1.get("thrown_error") == null
	var r2 := _run({"title": null, "event": "ok", "hide_present": true})
	proof["title_null_illegal_argument_before_ops"] = r2.get("ops") == [] and r2.get("thrown_error") == "illegal_argument" and r2.get("thrown_stage") == "dialog_create" and r2.get("shown") == false and r2.get("hidden") == false and r2.get("confirmed_run") == false and r2.get("bundle_lookups") == [] and r2.get("title") == null and r2.get("update_registered") == false and r2.get("hidden_listener_registered") == false
	var r3a := _run({"mobile": true})
	var r3b := _run({"text": null})
	var r3c := _run({"text": "@missing.key"})
	proof["mobile_width400_desktop500_center_align"] = r3a.get("cont_width") == 400.0 and r1.get("cont_width") == 500.0 and r3a.get("ops")[7] == ["cont_add_text", 400.0, "are you sure", "are you sure", true, 4.0] and r1.get("ops")[8] == ["set_alignment", 1, 1] and r1.get("label_align") == 1 and r1.get("line_align") == 1 and r3b.get("text_display") == "" and r3b.get("shown") == true and r3c.get("text_display") == "@missing.key"
	var r4a := _run({"event": "cancel"})
	var r4b := _run({"event": "escape"})
	var r4c := _run({"event": "back"})
	proof["cancel_escape_back_hide_synchronously"] = _op_names(r4a)[-1] == "hide" and _op_names(r4b)[-1] == "hide" and _op_names(r4c)[-1] == "hide" and r4a.get("hidden") == true and r4b.get("hidden") == true and r4c.get("hidden") == true and r4a.get("hide_posted") == false and r4c.get("hide_posted") == false and r4a.get("confirmed_run") == false and r1.get("ops")[11] == ["buttons_button", "@cancel", "Cancel!", "cancel", "hide"] and r1.get("ops")[14] == ["key_down", "escape", "hide"] and r1.get("ops")[15] == ["key_down", "back", "hide"]
	var r5a := _run({"event": "ok"})
	var r5b := _run({"event": "enter"})
	var r5c := _run({"event": "ok", "confirmed_throws": true})
	proof["ok_enter_hide_before_confirmed"] = _op_names(r5a).slice(-2) == ["hide", "confirmed_run"] and _op_names(r5b).slice(-2) == ["hide", "confirmed_run"] and r5a.get("hidden") == true and r5a.get("confirmed_run") == true and r5b.get("confirmed_run") == true and r5c.get("hidden") == true and r5c.get("confirmed_run") == true and r5c.get("thrown_error") == "callee_throw" and r5c.get("thrown_stage") == "confirmed_run" and r1.get("ops")[12] == ["buttons_button", "@ok", "OK!", "ok", "hide_then_confirmed"] and r1.get("ops")[13] == ["key_down", "enter", "hide_then_confirmed"]
	var r6a := _run({"event": "ok", "confirmed_present": false})
	var r6b := _run({"event": "enter", "confirmed_present": false})
	proof["confirmed_null_throws_after_hide"] = _op_names(r6a)[-1] == "hide" and r6a.get("hidden") == true and r6a.get("confirmed_run") == false and r6a.get("thrown_error") == "null_pointer" and r6a.get("thrown_stage") == "confirmed_run" and r6b.get("hidden") == true and r6b.get("thrown_error") == "null_pointer"
	var r7a := _run({"hide_present": true, "hide_result": true, "event": "update"})
	var r7b := _run({"hide_present": true, "hide_result": false, "event": "update"})
	var r7c := _run({"hide_present": true, "hide_throws": true, "event": "update"})
	var r7d := _run({"event": "update"})
	proof["hide_update_registered_only_when_present"] = r1.get("update_registered") == false and not _op_names(r1).has("update_registered") and r7a.get("update_registered") == true and _op_names(r7a).has("update_registered") and _op_names(r7a).slice(-2) == ["hide_get", "hide"] and r7a.get("hidden") == true and _op_names(r7b)[-1] == "hide_get" and r7b.get("hidden") == false and r7c.get("hidden") == false and r7c.get("thrown_error") == "callee_throw" and r7c.get("thrown_stage") == "hide_get" and _op_names(r7d) == _op_names(r1) and r7d.get("hidden") == false
	var r8 := _run({"event": "ok", "show_throws": true})
	proof["show_throw_after_initializer_not_shown"] = _op_names(r8) == _op_names(r1) and r8.get("thrown_error") == "callee_throw" and r8.get("thrown_stage") == "show" and r8.get("shown") == false and r8.get("hidden") == false and r8.get("confirmed_run") == false and r8.get("dialog").get("shown") == false and r8.get("text_display") == "are you sure"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08UI_SHOW_CONFIRM_PROOF " + JSON.stringify(proof))
	get_tree().quit()
