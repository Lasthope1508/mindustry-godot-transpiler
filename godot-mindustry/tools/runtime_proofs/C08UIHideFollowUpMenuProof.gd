extends Node

const state := preload("res://src/game/SourceUIState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"menu_id": 3, "follow_up_menus": {3: "dialog_a", 7: "dialog_b"}, "hide_throws": false}
	d.merge(over, true)
	return state.source_ui_hide_follow_up_menu_state(d["menu_id"], d["follow_up_menus"], d["hide_throws"])


func _op_names(r: Dictionary) -> Array:
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[0])
	return names


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({"menu_id": 9})
	proof["absent_noop_map_unchanged"] = r1.get("present") == false and r1.get("removed") == false and r1.get("hide_called") == false and r1.get("hidden") == false and r1.get("menus") == {3: "dialog_a", 7: "dialog_b"} and _op_names(r1) == ["contains_key"] and r1.get("thrown_error") == null
	var r2 := _run({})
	proof["present_remove_before_hide"] = r2.get("present") == true and r2.get("removed") == true and r2.get("hide_called") == true and r2.get("hidden") == true and r2.get("menus") == {7: "dialog_b"} and _op_names(r2) == ["contains_key", "remove", "hide"]
	var r3 := _run({"follow_up_menus": {3: null, 7: "dialog_b"}})
	proof["null_value_npe_after_remove"] = r3.get("thrown_error") == "NullPointerException" and r3.get("thrown_stage") == "hide" and r3.get("removed") == true and r3.get("hide_called") == true and r3.get("hidden") == false and r3.get("menus") == {7: "dialog_b"}
	var r4 := _run({"hide_throws": true})
	proof["hide_throw_entry_already_gone"] = r4.get("thrown_error") == "hide_throw" and r4.get("thrown_stage") == "hide" and r4.get("removed") == true and r4.get("hidden") == false and r4.get("menus") == {7: "dialog_b"}
	var input_menus := {3: "dialog_a", 7: "dialog_b"}
	var r5 := _run({"follow_up_menus": input_menus})
	proof["other_entries_kept_input_not_mutated"] = r5.get("menus") == {7: "dialog_b"} and input_menus == {3: "dialog_a", 7: "dialog_b"}
	var r6 := _run({"menu_id": -2, "follow_up_menus": {-2: "dialog_neg", 0: "dialog_zero"}})
	var r6b := _run({"menu_id": 0, "follow_up_menus": {-2: "dialog_neg", 0: "dialog_zero"}})
	proof["negative_and_zero_menu_ids"] = r6.get("hidden") == true and r6.get("menus") == {0: "dialog_zero"} and r6b.get("hidden") == true and r6b.get("menus") == {-2: "dialog_neg"}
	var r7 := _run({})
	var hide_ops: Array = []
	for op in r7.get("ops"):
		if op[0] == "hide":
			hide_ops.append(op)
	proof["hide_called_once_with_value"] = hide_ops == [["hide", "dialog_a"]] and r7.get("hide_called") == true
	var r8 := _run({})
	proof["ops_order_contains_remove_hide"] = r8.get("ops") == [["contains_key", 3], ["remove", 3], ["hide", "dialog_a"]]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08UI_HIDE_FOLLOW_UP_MENU_PROOF " + JSON.stringify(proof))
	get_tree().quit()
