extends Node

const state := preload("res://src/game/SourceUIState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"title_text": "Plain title", "text": "hello text", "bundle_texts": {"ok": "OK!", "dialog.title": "Welcome", "dollar.key": "Dollar"}, "event": "none", "show_throws": false}
	d.merge(over, true)
	return state.source_ui_show_small_state(d["title_text"], d["text"], d["bundle_texts"], d["event"], d["show_throws"])


func _op_names(r: Dictionary) -> Array:
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[0])
	return names


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["ops_order_margin10_title_image_before_show"] = _op_names(r1) == ["dialog_create", "cont_margin_add_text", "title_table_row", "title_table_image", "buttons_button", "close_on_back", "show"] and r1.get("ops")[1] == ["cont_margin_add_text", 10, "hello text", "hello text"] and r1.get("title") == "Plain title" and r1.get("title_display") == "Plain title" and r1.get("text_display") == "hello text" and r1.get("cont_margin") == 10 and r1.get("ok_size") == [110, 50] and r1.get("ok_pad") == 4 and r1.get("fill_parent") == false and r1.get("shown") == true and r1.get("dialog").get("shown") == true and r1.get("thrown_error") == null
	var r2 := _run({"title_text": null, "event": "ok"})
	proof["title_null_illegal_argument_before_ops"] = r2.get("ops") == [] and r2.get("thrown_error") == "illegal_argument" and r2.get("thrown_stage") == "dialog_create" and r2.get("shown") == false and r2.get("hidden") == false and r2.get("bundle_lookups") == [] and r2.get("title") == null
	var r3a := _run({"title_text": "@dialog.title"})
	var r3b := _run({"title_text": "$dollar.key"})
	var r3c := _run({"title_text": "@missing.title"})
	var r3d := _run({"title_text": "@"})
	proof["title_bundle_resolves_raw_fallback"] = r3a.get("title_display") == "Welcome" and r3b.get("title_display") == "Dollar" and r3c.get("title_display") == "@missing.title" and r3d.get("title_display") == "@" and r3a.get("bundle_lookups") == ["dialog.title", "ok"] and r3a.get("title") == "@dialog.title"
	proof["title_table_image_accent_height3_growx_pad2"] = r1.get("ops")[2] == ["title_table_row"] and r1.get("ops")[3] == ["title_table_image", "ffd37f", 3.0, true, 2.0] and r1.get("title_image_color") == "ffd37f" and r1.get("title_image_height") == 3.0 and r1.get("title_image_grow_x") == true and r1.get("title_image_pad") == 2.0 and r1.get("dialog").get("title_image_color") == "ffd37f"
	var r5a := _run({"text": null})
	var r5b := _run({"text": "@dollar.key"})
	var r5c := _run({"text": "@missing.key"})
	proof["text_null_empty_bundle_raw_fallback"] = r5a.get("text_display") == "" and r5a.get("shown") == true and r5a.get("thrown_error") == null and r5a.get("bundle_lookups") == ["ok"] and r5b.get("text_display") == "Dollar" and r5c.get("text_display") == "@missing.key" and r1.get("ok_display") == "OK!"
	var r6 := _run({"event": "ok"})
	proof["ok_button_hides_synchronously"] = _op_names(r6)[-1] == "hide" and r6.get("hidden") == true and r6.get("hide_posted") == false and r6.get("shown") == true
	var r7a := _run({"event": "back"})
	var r7b := _run({"event": "enter"})
	proof["back_posts_hide_enter_does_not_close"] = _op_names(r7a).slice(-2) == ["post_hide", "close_callback_empty"] and r7a.get("hide_posted") == true and r7a.get("hidden") == false and _op_names(r7b) == _op_names(r1) and r7b.get("enter_closes") == false and r7b.get("hidden_listener_registered") == false and r7b.get("shown") == true
	var r8 := _run({"event": "ok", "show_throws": true})
	proof["show_throw_after_initializer_not_shown"] = _op_names(r8) == _op_names(r1) and r8.get("thrown_error") == "callee_throw" and r8.get("thrown_stage") == "show" and r8.get("shown") == false and r8.get("hidden") == false and r8.get("dialog").get("shown") == false and r8.get("text_display") == "hello text"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08UI_SHOW_SMALL_PROOF " + JSON.stringify(proof))
	get_tree().quit()
