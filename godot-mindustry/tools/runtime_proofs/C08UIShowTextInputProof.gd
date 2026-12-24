extends Node

const state := preload("res://src/game/SourceUIState.gd")


func _show(over: Dictionary) -> Dictionary:
	var d := {"mobile": false, "title_text": "@title.key", "text": "@desc.key", "text_length": 10, "def": "abc", "numbers": false, "allow_empty": false, "confirmed": "confirmed_cb", "closed": "closed_cb", "bundle_texts": {"title.key": "Title!", "desc.key": "Describe!", "cancel": "Cancel!", "ok": "OK!"}, "event": "none", "field_text": "xyz", "callback_throws": false}
	d.merge(over, true)
	return state.source_ui_show_text_input_state(d["mobile"], d["title_text"], d["text"], d["text_length"], d["def"], d["numbers"], d["allow_empty"], d["confirmed"], d["closed"], d["bundle_texts"], d["event"], d["field_text"], d["callback_throws"])


func _op_names(r: Dictionary) -> Array:
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[0])
	return names


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _show({"mobile": true, "numbers": true, "allow_empty": true, "text_length": -5, "def": null})
	var r1b := _show({"mobile": true, "title_text": "Plain title", "text": "$desc.key", "def": "seed"})
	proof["mobile_bundle_and_text_input_fields"] = r1.get("leg") == "mobile" and r1.get("description") == "Describe!" and r1.get("title") == "Title!" and r1.get("bundle_lookups") == ["desc.key", "title.key"] and r1.get("text_input") == {"title": "Title!", "text": null, "numeric": true, "max_length": -5, "accepted": "confirmed_cb", "canceled": "closed_cb", "allow_empty": true, "message": "Describe!", "multiline": false} and _op_names(r1) == ["bundle_get", "bundle_get", "get_text_input"] and r1.get("dialog") == null and r1.get("filter") == null and r1.get("ok_disabled") == null and r1.get("thrown_error") == null and r1b.get("description") == "$desc.key" and r1b.get("title") == "Plain title" and r1b.get("bundle_lookups") == [] and r1b.get("text_input").get("text") == "seed" and r1b.get("text_input").get("max_length") == 10 and r1b.get("text_input").get("allow_empty") == false
	var r2 := _show({"mobile": true, "text": null})
	var r2b := _show({"mobile": true, "title_text": "plain", "text": "@", "bundle_texts": {}})
	var r2c := _show({"mobile": true, "title_text": null})
	proof["mobile_null_text_before_title_and_at_sign_key"] = r2.get("thrown_error") == "NullPointerException" and r2.get("thrown_stage") == "description" and r2.get("ops") == [] and r2.get("bundle_lookups") == [] and r2.get("description") == null and r2.get("text_input") == null and r2b.get("description") == "??????" and r2b.get("bundle_lookups") == [""] and r2b.get("title") == "plain" and r2c.get("description") == "Describe!" and r2c.get("thrown_error") == "NullPointerException" and r2c.get("thrown_stage") == "title" and _op_names(r2c) == ["bundle_get"] and r2c.get("text_input") == null
	var r3 := _show({"mobile": true, "confirmed": null, "closed": null})
	var r3b := _show({"mobile": true, "confirmed": null, "event": "accepted", "field_text": "typed"})
	var r3c := _show({"mobile": true, "closed": null, "event": "canceled"})
	var r3d := _show({"mobile": true, "event": "accepted", "field_text": "typed"})
	var r3e := _show({"mobile": true, "event": "accepted", "callback_throws": true})
	proof["mobile_null_callbacks_setup_and_accepted_canceled_throw"] = r3.get("thrown_error") == null and r3.get("text_input").get("accepted") == null and r3.get("text_input").get("canceled") == null and r3b.get("thrown_error") == "NullPointerException" and r3b.get("thrown_stage") == "accepted_callback" and r3b.get("confirmed_called") == true and r3b.get("confirmed_arg") == "typed" and r3c.get("thrown_error") == "NullPointerException" and r3c.get("thrown_stage") == "canceled_callback" and r3c.get("closed_called") == true and r3d.get("confirmed_called") == true and r3d.get("confirmed_arg") == "typed" and r3d.get("thrown_error") == null and r3e.get("thrown_error") == "callback_throw" and r3e.get("hidden") == false
	var r4 := _show({})
	var r4b := _show({"numbers": true, "bundle_texts": {}})
	var r4c := _show({"title_text": "$title.key", "text": "$desc.key"})
	proof["nonmobile_dialog_setup_ops_and_label_bundle_fallback"] = r4.get("leg") == "non_mobile" and r4.get("title") == "@title.key" and r4.get("title_display") == "Title!" and r4.get("cont_text_display") == "Describe!" and r4.get("description") == null and r4.get("filter") == "always_true" and r4.get("field_initial_text") == "abc" and r4.get("ok_disabled") == false and r4.get("shown") == true and r4.get("keyboard_focus") == true and r4.get("cursor_position") == 3 and r4.get("bundle_lookups") == ["title.key", "desc.key", "cancel", "ok"] and _op_names(r4) == ["dialog_create", "cont_add_text", "field_create", "field_set_max_length", "field_set_filter", "buttons_defaults", "button", "button", "disabled_predicate", "key_down_enter", "close_on_back", "show", "set_keyboard_focus", "set_cursor_position"] and r4.get("dialog").get("cont_margin") == 30 and r4.get("dialog").get("pad_right") == 6.0 and r4.get("dialog").get("field_width") == 330.0 and r4.get("dialog").get("field_height") == 50.0 and r4.get("dialog").get("buttons_size") == [120, 54] and r4.get("dialog").get("buttons_pad") == 4 and r4.get("dialog").get("cancel_display") == "Cancel!" and r4.get("dialog").get("ok_display") == "OK!" and r4b.get("filter") == "digits_only" and r4b.get("title_display") == "@title.key" and r4b.get("cont_text_display") == "@desc.key" and r4b.get("dialog").get("cancel_display") == "@cancel" and r4b.get("dialog").get("ok_display") == "@ok" and r4c.get("title_display") == "Title!" and r4c.get("cont_text_display") == "Describe!"
	var r5 := _show({"title_text": null})
	var r5b := _show({"text": null, "def": ""})
	proof["nonmobile_null_title_illegal_argument_and_null_text_label"] = r5.get("thrown_error") == "IllegalArgumentException" and r5.get("thrown_stage") == "dialog_create" and r5.get("ops") == [] and r5.get("dialog") == null and r5.get("shown") == false and r5.get("bundle_lookups") == [] and r5b.get("thrown_error") == null and r5b.get("cont_text_display") == "" and r5b.get("field_initial_text") == "" and r5b.get("cursor_position") == 0 and r5b.get("ok_disabled") == true
	var r6 := _show({"def": null})
	var r6b := _show({"def": "a😀b", "text_length": 2})
	var r6c := _show({"def": "abcdef", "text_length": -3})
	proof["nonmobile_def_null_throws_after_show_focus_cursor_utf16"] = r6.get("thrown_error") == "NullPointerException" and r6.get("thrown_stage") == "cursor_position" and r6.get("shown") == true and r6.get("keyboard_focus") == true and r6.get("cursor_position") == null and r6.get("field_initial_text") == "" and _op_names(r6).slice(-2) == ["show", "set_keyboard_focus"] and r6b.get("cursor_position") == 4 and r6b.get("field_initial_text") == "a😀b" and r6b.get("dialog").get("max_length") == 2 and r6c.get("field_initial_text") == "abcdef" and r6c.get("dialog").get("max_length") == -3 and r6c.get("cursor_position") == 6
	var r7 := _show({"event": "cancel"})
	var r7b := _show({"event": "cancel", "callback_throws": true})
	var r7c := _show({"event": "cancel", "closed": null})
	var r7d := _show({"event": "ok", "field_text": "hello"})
	var r7e := _show({"event": "ok", "field_text": "hello", "callback_throws": true})
	var r7f := _show({"event": "ok", "field_text": "hello", "confirmed": null})
	proof["cancel_ok_callback_before_hide_and_throw_no_hide"] = r7.get("closed_called") == true and r7.get("hidden") == true and _op_names(r7).slice(-2) == ["closed_run", "hide"] and r7b.get("thrown_error") == "callback_throw" and r7b.get("thrown_stage") == "cancel_callback" and r7b.get("hidden") == false and _op_names(r7b).slice(-1) == ["closed_run"] and r7c.get("thrown_error") == "NullPointerException" and r7c.get("hidden") == false and r7d.get("confirmed_called") == true and r7d.get("confirmed_arg") == "hello" and r7d.get("hidden") == true and _op_names(r7d).slice(-2) == ["confirmed_get", "hide"] and r7e.get("thrown_error") == "callback_throw" and r7e.get("thrown_stage") == "ok_callback" and r7e.get("hidden") == false and r7f.get("thrown_error") == "NullPointerException" and r7f.get("thrown_stage") == "ok_callback" and r7f.get("hidden") == false
	var r8 := _show({"event": "enter", "field_text": ""})
	var r8b := _show({"event": "enter", "field_text": "", "allow_empty": true})
	var r8c := _show({"event": "ok", "field_text": ""})
	var r8d := _show({"event": "back"})
	var r8e := _show({"event": "back", "callback_throws": true})
	var r8f := _show({"event": "back", "closed": null})
	proof["enter_empty_asymmetry_back_post_hide_and_ok_disabled"] = r8.get("confirmed_called") == false and r8.get("closed_called") == false and r8.get("hidden") == false and r8.get("ok_disabled") == true and r8b.get("confirmed_called") == true and r8b.get("confirmed_arg") == "" and r8b.get("hidden") == true and r8b.get("ok_disabled") == false and r8c.get("confirmed_called") == false and r8c.get("hidden") == false and r8c.get("ok_disabled") == true and r8d.get("closed_called") == true and r8d.get("hide_posted") == true and r8d.get("hidden") == false and _op_names(r8d).slice(-2) == ["post_hide", "closed_run"] and r8e.get("thrown_error") == "callback_throw" and r8e.get("thrown_stage") == "back_callback" and r8e.get("hide_posted") == true and r8f.get("thrown_error") == "NullPointerException" and r8f.get("hide_posted") == true and r8f.get("hidden") == false
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08UI_SHOW_TEXT_INPUT_PROOF " + JSON.stringify(proof))
	get_tree().quit()
