
extends Node

const state := preload("res://src/game/SourceUIState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"title": "@info", "text": "done", "bundle_texts": {"info": "Info", "ok": "OK!"}, "confirmed_present": true, "confirmed_throws": false, "event": "none", "show_throws": false}
	d.merge(over, true)
	return state.source_ui_show_ok_text_state(d["title"], d["text"], d["bundle_texts"], d["confirmed_present"], d["confirmed_throws"], d["event"], d["show_throws"])


func _op_names(r: Dictionary) -> Array:
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[0])
	return names


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["ops_order_single_ok_button_before_show"] = _op_names(r1) == ["base_dialog_create", "set_fill_parent", "title_set_alignment", "title_table_row", "title_image", "hidden_listener", "shown_listener", "cont_add_text", "set_alignment", "buttons_defaults", "set_fill_parent", "buttons_button", "show"] and r1.get("ops")[1] == ["set_fill_parent", true] and r1.get("ops")[10] == ["set_fill_parent", false] and r1.get("ops")[11] == ["buttons_button", "@ok", "OK!", "hide_then_confirmed"] and r1.get("fill_parent") == false and r1.get("fill_parent_ctor") == true and r1.get("title_align") == 1 and r1.get("title_image_color") == "ffd37f" and r1.get("title_image_height") == 3.0 and r1.get("title_image_pad") == 4.0 and r1.get("should_pause") == false and r1.get("hidden_listener_registered") == true and r1.get("shown_listener_registered") == true and r1.get("buttons_default_size") == [200, 54] and r1.get("buttons_default_pad") == 2 and r1.get("title_display") == "Info" and r1.get("ok_display") == "OK!" and r1.get("bundle_lookups") == ["info", "ok"] and r1.get("shown") == true and r1.get("dialog").get("shown") == true and r1.get("thrown_error") == null
	var r2 := _run({"title": null, "event": "ok"})
	proof["title_null_illegal_argument_before_ops"] = r2.get("ops") == [] and r2.get("thrown_error") == "illegal_argument" and r2.get("thrown_stage") == "dialog_create" and r2.get("shown") == false and r2.get("hidden") == false and r2.get("confirmed_run") == false and r2.get("bundle_lookups") == [] and r2.get("title") == null and r2.get("hidden_listener_registered") == false and r2.get("shown_listener_registered") == false
	var r3a := _run({"text": null})
	var r3b := _run({"text": "@missing.key"})
	proof["fixed_width500_center_align"] = r1.get("cont_width") == 500.0 and r1.get("ops")[7] == ["cont_add_text", 500.0, "done", "done", true, 4.0] and r1.get("ops")[8] == ["set_alignment", 1, 1] and r1.get("label_align") == 1 and r1.get("line_align") == 1 and r3a.get("text_display") == "" and r3a.get("shown") == true and r3b.get("text_display") == "@missing.key"
	var r4a := _run({"event": "ok"})
	var r4b := _run({"event": "ok", "confirmed_throws": true})
	proof["ok_hide_before_confirmed"] = _op_names(r4a).slice(-2) == ["hide", "confirmed_run"] and r4a.get("hidden") == true and r4a.get("confirmed_run") == true and r4b.get("hidden") == true and r4b.get("confirmed_run") == true and r4b.get("thrown_error") == "callee_throw" and r4b.get("thrown_stage") == "confirmed_run"
	var r5 := _run({"event": "ok", "confirmed_present": false})
	proof["confirmed_null_throws_after_hide"] = _op_names(r5)[-1] == "hide" and r5.get("hidden") == true and r5.get("confirmed_run") == false and r5.get("thrown_error") == "null_pointer" and r5.get("thrown_stage") == "confirmed_run"
	var r6a := _run({"event": "enter"})
	var r6b := _run({"event": "escape"})
	var r6c := _run({"event": "back"})
	proof["no_keydown_enter_escape_back_noop"] = _op_names(r6a) == _op_names(r1) and _op_names(r6b) == _op_names(r1) and _op_names(r6c) == _op_names(r1) and r6a.get("hidden") == false and r6b.get("hidden") == false and r6c.get("hidden") == false and r6a.get("hide_posted") == false and r6a.get("confirmed_run") == false and not _op_names(r1).has("key_down")
	var r7a := _run({"bundle_texts": {}})
	var r7b := _run({"title": "plain", "text": "$body", "bundle_texts": {"body": "Body!"}})
	proof["text_null_bundle_fallback_ok_resolves"] = r7a.get("title_display") == "@info" and r7a.get("ok_display") == "@ok" and r7a.get("bundle_lookups") == ["info", "ok"] and r7b.get("title_display") == "plain" and r7b.get("text_display") == "Body!" and r7b.get("ok_display") == "@ok" and r7b.get("bundle_lookups") == ["body", "ok"]
	var r8 := _run({"event": "ok", "show_throws": true})
	proof["show_throw_after_initializer_not_shown"] = _op_names(r8) == _op_names(r1) and r8.get("thrown_error") == "callee_throw" and r8.get("thrown_stage") == "show" and r8.get("shown") == false and r8.get("hidden") == false and r8.get("confirmed_run") == false and r8.get("dialog").get("shown") == false and r8.get("text_display") == "done"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08UI_SHOW_OK_TEXT_PROOF " + JSON.stringify(proof))
	get_tree().quit()
