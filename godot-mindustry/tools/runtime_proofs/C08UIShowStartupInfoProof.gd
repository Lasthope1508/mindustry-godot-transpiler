extends Node

const state := preload("res://src/game/SourceUIState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"info": "hello startup", "bundle_texts": {"ok": "OK!", "startup.title": "Welcome", "dollar.key": "Dollar"}, "event": "none", "show_throws": false}
	d.merge(over, true)
	return state.source_ui_show_startup_info_state(d["info"], d["bundle_texts"], d["event"], d["show_throws"])


func _op_names(r: Dictionary) -> Array:
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[0])
	return names


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["ops_order_dialog_initializer_before_show"] = _op_names(r1) == ["dialog_create", "cont_cell_grow_x", "cont_margin", "cont_add_text", "set_alignment", "buttons_button", "close_on_back", "show"] and r1.get("title") == "" and r1.get("title_display") == "" and r1.get("info_display") == "hello startup" and r1.get("cont_margin") == 15 and r1.get("label_width") == 400.0 and r1.get("wrap") == true and r1.get("ok_size") == [110, 50] and r1.get("ok_pad") == 4 and r1.get("shown") == true and r1.get("dialog").get("shown") == true and r1.get("thrown_error") == null
	proof["align_left_one_arg_both_axes"] = r1.get("label_align") == 8 and r1.get("line_align") == 8 and r1.get("ops")[4] == ["set_alignment", 8] and r1.get("fill_parent") == false and r1.get("dialog").get("label_align") == 8
	var r3 := _run({"info": null})
	proof["info_null_empty_no_throw"] = r3.get("info_display") == "" and r3.get("shown") == true and r3.get("thrown_error") == null and _op_names(r3) == _op_names(r1) and r3.get("bundle_lookups") == ["ok"]
	var r4a := _run({"info": "@startup.title"})
	var r4b := _run({"info": "$dollar.key"})
	var r4c := _run({"info": "@missing.key"})
	var r4d := _run({"info": "@"})
	proof["bundle_at_dollar_raw_fallback_ok_resolves"] = r4a.get("info_display") == "Welcome" and r4b.get("info_display") == "Dollar" and r4c.get("info_display") == "@missing.key" and r4d.get("info_display") == "@" and r1.get("ok_display") == "OK!" and r4a.get("bundle_lookups") == ["startup.title", "ok"] and r4c.get("bundle_lookups") == ["missing.key", "ok"]
	var r5 := _run({"event": "ok"})
	proof["ok_button_hides_synchronously"] = _op_names(r5)[-1] == "hide" and r5.get("hidden") == true and r5.get("hide_posted") == false and r5.get("shown") == true
	var r6 := _run({"event": "back"})
	proof["back_posts_hide_empty_callback"] = _op_names(r6).slice(-2) == ["post_hide", "close_callback_empty"] and r6.get("hide_posted") == true and r6.get("hidden") == false and r6.get("shown") == true
	var r7 := _run({"event": "enter"})
	proof["enter_does_not_close_no_hidden_listener"] = _op_names(r7) == _op_names(r1) and r7.get("enter_closes") == false and r7.get("hidden") == false and r7.get("hide_posted") == false and r7.get("hidden_listener_registered") == false and r7.get("shown") == true
	var r8 := _run({"event": "ok", "show_throws": true})
	proof["show_throw_after_initializer_not_shown"] = _op_names(r8) == ["dialog_create", "cont_cell_grow_x", "cont_margin", "cont_add_text", "set_alignment", "buttons_button", "close_on_back", "show"] and r8.get("thrown_error") == "callee_throw" and r8.get("thrown_stage") == "show" and r8.get("shown") == false and r8.get("hidden") == false and r8.get("dialog").get("shown") == false and r8.get("info_display") == "hello startup"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08UI_SHOW_STARTUP_INFO_PROOF " + JSON.stringify(proof))
	get_tree().quit()
