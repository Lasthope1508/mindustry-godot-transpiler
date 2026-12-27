extends Node

const state := preload("res://src/game/SourceUIState.gd")


func _old_label() -> Dictionary:
	return {"token": "old_label", "x": 1.0, "y": 2.0, "text": "old", "flags": 3, "duration": 9.0, "font_size": 2.5, "parent": "parent_token", "z": 42.0}


func _new_label() -> Dictionary:
	return {"token": "new_label", "x": 0.0, "y": 0.0, "text": "sample text", "flags": 3, "duration": 0.0, "font_size": 1.0, "parent": null, "z": 151.0}


func _run(over: Dictionary) -> Dictionary:
	var d := {"info": "hello", "id": 7, "duration": 5.0, "worldx": 80.0, "worldy": 160.0, "flags": 3, "labels": {7: _old_label(), 9: "other_label"}, "created_label": _new_label(), "label_remove_throws": false, "label_add_throws": false}
	d.merge(over, true)
	return state.source_ui_show_label_state(d["info"], d["id"], d["duration"], d["worldx"], d["worldy"], d["flags"], d["labels"], d["created_label"], d["label_remove_throws"], d["label_add_throws"])


func _op_names(r: Dictionary) -> Array:
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[0])
	return names


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["show_reused_label_five_fields_ops_order_add"] = _op_names(r1) == ["labels_get", "assign_x", "assign_y", "assign_text", "assign_flags", "assign_duration", "label_add"] and r1.get("label_reused") == true and r1.get("label_created") == false and r1.get("label").get("token") == "old_label" and r1.get("label").get("x") == 80.0 and r1.get("label").get("y") == 160.0 and r1.get("label").get("text") == "hello" and r1.get("label").get("flags") == 3 and r1.get("label").get("duration") == 5.0 and r1.get("label").get("font_size") == 2.5 and r1.get("label").get("parent") == "parent_token" and r1.get("label").get("z") == 42.0 and r1.get("labels").get(7) == r1.get("label") and r1.get("labels").get(9) == "other_label" and r1.get("added") == true and r1.get("thrown_error") == null
	var r2 := _run({"info": null})
	proof["delete_leg_removes_from_map_then_label_remove"] = _op_names(r2) == ["labels_remove", "label_remove"] and r2.get("deleted_label").get("token") == "old_label" and r2.get("deleted_label_removed") == true and not r2.get("labels").has(7) and r2.get("labels").get(9) == "other_label" and r2.get("label") == null and r2.get("label_created") == false and r2.get("added") == false and r2.get("thrown_error") == null
	var r3 := _run({"info": null, "id": 404})
	var r3b := _run({"info": null, "label_remove_throws": true})
	proof["delete_missing_id_noop_remove_throw_map_erased"] = _op_names(r3) == ["labels_remove"] and r3.get("deleted_label") == null and r3.get("deleted_label_removed") == false and r3.get("labels").size() == 2 and r3.get("thrown_error") == null and _op_names(r3b) == ["labels_remove", "label_remove"] and r3b.get("thrown_error") == "callee_throw" and r3b.get("thrown_stage") == "label_remove" and r3b.get("deleted_label_removed") == false and not r3b.get("labels").has(7) and r3b.get("deleted_label").get("token") == "old_label"
	var r4 := _run({"id": 11})
	var r4b := _run({"labels": {7: null, 9: "other_label"}})
	proof["create_leg_supplier_puts_new_label_stored_null_overwritten"] = _op_names(r4) == ["labels_get", "world_label_create", "labels_put", "assign_x", "assign_y", "assign_text", "assign_flags", "assign_duration", "label_add"] and r4.get("label_created") == true and r4.get("label_reused") == false and r4.get("label").get("token") == "new_label" and r4.get("label").get("font_size") == 1.0 and r4.get("label").get("parent") == null and r4.get("label").get("z") == 151.0 and r4.get("labels").get(11) == r4.get("label") and r4b.get("label_created") == true and r4b.get("label").get("token") == "new_label" and r4b.get("labels").get(7) == r4b.get("label")
	var r5a := _run({"flags": 256})
	var r5b := _run({"flags": 128})
	var r5c := _run({"flags": -129})
	proof["byte_flags_wrap_256_128_negative"] = r5a.get("flags_byte") == 0 and r5a.get("label").get("flags") == 0 and r5b.get("flags_byte") == -128 and r5b.get("label").get("flags") == -128 and r5c.get("flags_byte") == 127 and r5c.get("label").get("flags") == 127 and r1.get("flags_byte") == 3
	var r6 := _run({"info": "@label.key", "duration": -1.5, "worldx": -8.0, "worldy": 0.0})
	var r6b := _run({"duration": NAN})
	proof["duration_position_verbatim_negative_nan_text_raw"] = r6.get("text") == "@label.key" and r6.get("label").get("text") == "@label.key" and r6.get("duration") == -1.5 and r6.get("label").get("duration") == -1.5 and r6.get("label").get("x") == -8.0 and r6.get("label").get("y") == 0.0 and is_nan(r6b.get("duration")) and is_nan(r6b.get("label").get("duration")) and r6b.get("added") == true
	var r7 := _run({"id": 11, "label_add_throws": true})
	proof["add_throw_map_and_fields_already_updated"] = r7.get("thrown_error") == "callee_throw" and r7.get("thrown_stage") == "label_add" and r7.get("added") == false and _op_names(r7)[-1] == "label_add" and r7.get("labels").get(11) == r7.get("label") and r7.get("label").get("x") == 80.0 and r7.get("label").get("text") == "hello" and r7.get("label").get("duration") == 5.0
	var input_labels := {7: _old_label(), 9: "other_label"}
	var r8 := _run({"id": 11, "created_label": null})
	var r8b := _run({"labels": input_labels})
	proof["created_null_label_npe_at_x_assign_map_holds_null"] = r8.get("thrown_error") == "NullPointerException" and r8.get("thrown_stage") == "label_x_assign" and _op_names(r8) == ["labels_get", "world_label_create", "labels_put"] and r8.get("label") == null and r8.get("labels").has(11) and r8.get("labels").get(11) == null and r8.get("added") == false and input_labels.get(7).get("text") == "old" and r8b.get("label").get("text") == "hello"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08UI_SHOW_LABEL_PROOF " + JSON.stringify(proof))
	get_tree().quit()
