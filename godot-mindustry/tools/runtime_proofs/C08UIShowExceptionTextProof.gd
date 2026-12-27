extends Node

const state := preload("res://src/game/SourceUIState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"loadfrag_present": true, "loadfrag_hide_throws": false, "text": "Boom happened", "exc_present": true, "exc_messages": ["outer", null, "root cause"], "neat_error": "> Runtime: 'root cause'\n", "bundle_texts": {"error.title": "Error!", "details": "Details", "ok": "OK!", "custom.key": "Custom text"}, "event": "none", "show_throws": false}
	d.merge(over, true)
	return state.source_ui_show_exception_text_state(d["loadfrag_present"], d["loadfrag_hide_throws"], d["text"], d["exc_present"], d["exc_messages"], d["neat_error"], d["bundle_texts"], d["event"], d["show_throws"])


func _op_names(r: Dictionary) -> Array:
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[0])
	return names


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	var r_guard := _run({"loadfrag_present": false, "text": null, "exc_present": false, "exc_messages": []})
	proof["loadfrag_null_absolute_noop"] = _op_names(r_guard) == [] and r_guard.get("shown") == false and r_guard.get("thrown_error") == null and r_guard.get("bundle_lookups") == [] and r_guard.get("dialog").is_empty()
	var r_hide := _run({"loadfrag_hide_throws": true})
	var r_exc := _run({"exc_present": false, "exc_messages": []})
	proof["hide_before_dialog_throw_and_exc_null_npe"] = _op_names(r_hide) == ["loadfrag_hide"] and r_hide.get("thrown_error") == "callee_throw" and r_hide.get("thrown_stage") == "loadfrag_hide" and _op_names(r_exc) == ["loadfrag_hide", "dialog_create", "get_final_message"] and r_exc.get("thrown_error") == "NullPointerException" and r_exc.get("thrown_stage") == "get_final_message" and r_exc.get("shown") == false
	proof["ops_order_fill_parent_title_image_text"] = _op_names(r1) == ["loadfrag_hide", "dialog_create", "get_final_message", "set_fill_parent", "cont_margin", "cont_add_error_title", "cont_row", "cont_image", "cont_row", "cont_add_text", "cont_row", "collapser_create", "collapser_pane", "cont_button_details", "cont_button_ok", "cont_row", "cont_add_collapser", "close_on_back", "show"] and r1.get("fill_parent") == true and r1.get("cont_margin") == 15 and r1.get("error_title_display") == "Error!" and r1.get("image_width") == 300.0 and r1.get("image_pad") == 2 and r1.get("image_colspan") == 2 and r1.get("image_height") == 4.0 and r1.get("image_color") == "scarlet" and r1.get("text_colspan") == 2 and r1.get("wrap") == true and r1.get("grow_x") == true and r1.get("label_align") == 1 and r1.get("shown") == true
	var r_at := _run({"text": "@custom.key"})
	var r_missing := _run({"text": "@missing.key"})
	var r_bare := _run({"text": "@"})
	proof["bundle_explicit_get_no_raw_fallback"] = r_at.get("composed_text") == "Custom text\n[lightgray](root cause)" and r_missing.get("composed_text") == "???missing.key???\n[lightgray](root cause)" and r_bare.get("composed_text") == "??????\n[lightgray](root cause)" and r_at.get("bundle_lookups") == ["error.title", "custom.key", "details", "ok"] and r_missing.get("text_display") == r_missing.get("composed_text")
	var r_text := _run({"text": null})
	var r_nomsg := _run({"exc_messages": [null, null]})
	proof["text_null_npe_mid_initializer_message_suffix"] = _op_names(r_text) == ["loadfrag_hide", "dialog_create", "get_final_message", "set_fill_parent", "cont_margin", "cont_add_error_title", "cont_row", "cont_image", "cont_row"] and r_text.get("thrown_error") == "NullPointerException" and r_text.get("thrown_stage") == "text_starts_with" and r_text.get("bundle_lookups") == ["error.title"] and r1.get("message") == "root cause" and r1.get("composed_text") == "Boom happened\n[lightgray](root cause)" and r_nomsg.get("message") == null and r_nomsg.get("composed_text") == "Boom happened"
	var r_details := _run({"event": "details"})
	proof["collapser_collapsed_details_toggle_ok_no_pad"] = r1.get("collapser_collapsed") == true and r1.get("collapser_margin") == 14.0 and r1.get("collapser_text") == "> Runtime: 'root cause'\n" and r1.get("collapser_color") == "lightGray" and r1.get("details_size") == [180.0, 50.0] and r1.get("details_checked") == false and r1.get("details_display") == "Details" and r1.get("ok_size") == [110, 50] and r1.get("ok_has_pad") == false and r1.get("ok_display") == "OK!" and _op_names(r_details)[-1] == "collapser_toggle" and r_details.get("collapser_collapsed") == false and r_details.get("details_checked") == true
	var r_ok := _run({"event": "ok"})
	var r_back := _run({"event": "back"})
	var r_enter := _run({"event": "enter"})
	proof["ok_back_enter_events"] = _op_names(r_ok)[-1] == "hide" and r_ok.get("hidden") == true and r_ok.get("hide_posted") == false and _op_names(r_back).slice(-2) == ["post_hide", "close_callback_empty"] and r_back.get("hide_posted") == true and r_back.get("hidden") == false and _op_names(r_enter) == _op_names(r1) and r_enter.get("hidden") == false and r_enter.get("shown") == true
	var r_show := _run({"event": "ok", "show_throws": true})
	proof["show_throw_after_initializer_not_shown"] = _op_names(r_show) == _op_names(r1) and r_show.get("thrown_error") == "callee_throw" and r_show.get("thrown_stage") == "show" and r_show.get("shown") == false and r_show.get("hidden") == false and r_show.get("dialog").get("shown") == false
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08UI_SHOW_EXCEPTION_TEXT_PROOF " + JSON.stringify(proof))
	get_tree().quit()
