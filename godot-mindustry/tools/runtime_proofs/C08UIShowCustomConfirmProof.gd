extends Node

const state := preload("res://src/game/SourceUIState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"title": "@confirm", "text": "are you sure", "yes": "@yes", "no": "@no", "bundle_texts": {"confirm": "Confirm", "yes": "Yes!", "no": "No!"}, "mobile": false, "confirmed_present": true, "confirmed_throws": false, "denied_present": true, "denied_throws": false, "event": "none", "show_throws": false}
	d.merge(over, true)
	return state.source_ui_show_custom_confirm_state(d["title"], d["text"], d["yes"], d["no"], d["bundle_texts"], d["mobile"], d["confirmed_present"], d["confirmed_throws"], d["denied_present"], d["denied_throws"], d["event"], d["show_throws"])


func _op_names(r: Dictionary) -> Array:
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[0])
	return names


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["ops_order_no_before_yes_before_show"] = _op_names(r1) == ["base_dialog_create", "set_fill_parent", "title_set_alignment", "title_table_row", "title_image", "hidden_listener", "shown_listener", "cont_add_text", "set_alignment", "buttons_defaults", "set_fill_parent", "buttons_button", "buttons_button", "key_down", "key_down", "show"] and r1.get("ops")[1] == ["set_fill_parent", true] and r1.get("ops")[10] == ["set_fill_parent", false] and r1.get("ops")[11] == ["buttons_button", "@no", "No!", "hide_then_denied"] and r1.get("ops")[12] == ["buttons_button", "@yes", "Yes!", "hide_then_confirmed"] and r1.get("fill_parent") == false and r1.get("fill_parent_ctor") == true and r1.get("title_align") == 1 and r1.get("title_image_color") == "ffd37f" and r1.get("title_image_height") == 3.0 and r1.get("title_image_pad") == 4.0 and r1.get("should_pause") == false and r1.get("hidden_listener_registered") == true and r1.get("shown_listener_registered") == true and r1.get("buttons_default_size") == [200, 54] and r1.get("buttons_default_pad") == 2 and r1.get("title_display") == "Confirm" and r1.get("yes_display") == "Yes!" and r1.get("no_display") == "No!" and r1.get("bundle_lookups") == ["confirm", "no", "yes"] and r1.get("shown") == true and r1.get("dialog").get("shown") == true and r1.get("thrown_error") == null
	var r2 := _run({"title": null, "event": "yes"})
	proof["title_null_illegal_argument_before_ops"] = r2.get("ops") == [] and r2.get("thrown_error") == "illegal_argument" and r2.get("thrown_stage") == "dialog_create" and r2.get("shown") == false and r2.get("hidden") == false and r2.get("confirmed_run") == false and r2.get("denied_run") == false and r2.get("bundle_lookups") == [] and r2.get("title") == null and r2.get("hidden_listener_registered") == false and r2.get("shown_listener_registered") == false
	var r3a := _run({"mobile": true})
	var r3b := _run({"text": null})
	var r3c := _run({"text": "@missing.key"})
	proof["mobile_width400_desktop500_center_align"] = r3a.get("cont_width") == 400.0 and r1.get("cont_width") == 500.0 and r3a.get("ops")[7] == ["cont_add_text", 400.0, "are you sure", "are you sure", true, 4.0] and r1.get("ops")[8] == ["set_alignment", 1, 1] and r1.get("label_align") == 1 and r1.get("line_align") == 1 and r3b.get("text_display") == "" and r3b.get("shown") == true and r3c.get("text_display") == "@missing.key"
	var r4a := _run({"event": "no"})
	var r4b := _run({"event": "yes"})
	var r4c := _run({"event": "no", "denied_throws": true})
	var r4d := _run({"event": "yes", "confirmed_throws": true})
	proof["no_yes_hide_before_callback"] = _op_names(r4a).slice(-2) == ["hide", "denied_run"] and _op_names(r4b).slice(-2) == ["hide", "confirmed_run"] and r4a.get("hidden") == true and r4a.get("denied_run") == true and r4a.get("confirmed_run") == false and r4b.get("confirmed_run") == true and r4b.get("denied_run") == false and r4c.get("hidden") == true and r4c.get("denied_run") == true and r4c.get("thrown_error") == "callee_throw" and r4c.get("thrown_stage") == "denied_run" and r4d.get("hidden") == true and r4d.get("thrown_error") == "callee_throw" and r4d.get("thrown_stage") == "confirmed_run"
	var r5a := _run({"event": "no", "denied_present": false})
	var r5b := _run({"event": "yes", "confirmed_present": false})
	proof["denied_confirmed_null_throws_after_hide"] = _op_names(r5a)[-1] == "hide" and r5a.get("hidden") == true and r5a.get("denied_run") == false and r5a.get("thrown_error") == "null_pointer" and r5a.get("thrown_stage") == "denied_run" and _op_names(r5b)[-1] == "hide" and r5b.get("hidden") == true and r5b.get("confirmed_run") == false and r5b.get("thrown_error") == "null_pointer" and r5b.get("thrown_stage") == "confirmed_run"
	var r6a := _run({"event": "escape"})
	var r6b := _run({"event": "back"})
	var r6c := _run({"event": "enter"})
	proof["escape_back_hide_synchronously_enter_noop"] = _op_names(r6a)[-1] == "hide" and _op_names(r6b)[-1] == "hide" and r6a.get("hidden") == true and r6b.get("hidden") == true and r6a.get("hide_posted") == false and r6b.get("hide_posted") == false and r6a.get("confirmed_run") == false and r6a.get("denied_run") == false and _op_names(r6c) == _op_names(r1) and r6c.get("hidden") == false and r6c.get("shown") == true and r1.get("ops")[13] == ["key_down", "escape", "hide"] and r1.get("ops")[14] == ["key_down", "back", "hide"]
	var r7a := _run({"yes": null, "no": null})
	var r7b := _run({"yes": "@missing.yes", "no": "plain no"})
	proof["yes_no_null_labels_bundle_fallback"] = r7a.get("yes_display") == "" and r7a.get("no_display") == "" and r7a.get("shown") == true and r7a.get("bundle_lookups") == ["confirm"] and r7a.get("ops")[11] == ["buttons_button", null, "", "hide_then_denied"] and r7a.get("ops")[12] == ["buttons_button", null, "", "hide_then_confirmed"] and r7b.get("yes_display") == "@missing.yes" and r7b.get("no_display") == "plain no" and r7b.get("bundle_lookups") == ["confirm", "missing.yes"]
	var r8 := _run({"event": "yes", "show_throws": true})
	proof["show_throw_after_initializer_not_shown"] = _op_names(r8) == _op_names(r1) and r8.get("thrown_error") == "callee_throw" and r8.get("thrown_stage") == "show" and r8.get("shown") == false and r8.get("hidden") == false and r8.get("confirmed_run") == false and r8.get("denied_run") == false and r8.get("dialog").get("shown") == false and r8.get("text_display") == "are you sure"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08UI_SHOW_CUSTOM_CONFIRM_PROOF " + JSON.stringify(proof))
	get_tree().quit()
