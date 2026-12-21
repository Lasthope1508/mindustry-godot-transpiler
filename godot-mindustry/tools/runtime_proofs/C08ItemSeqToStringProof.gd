extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_item_seq_to_string_state("{copper:2}", "{\n  copper: 2\n}")
	proof["result_pretty"] = r0.get("result") == "{\n  copper: 2\n}"
	proof["ops_order"] = r0.get("ops") == [["write", "ItemSeq"], ["pretty_print", "{copper:2}"]]
	var r1 := state.source_item_seq_to_string_state("{}", "{}")
	proof["empty_seq"] = r1.get("result") == "{}" and r1.get("ops").size() == 2
	var r2 := state.source_item_seq_to_string_state("", "")
	proof["empty_texts"] = r2.get("result") == "" and r2.get("ops") == [["write", "ItemSeq"], ["pretty_print", ""]]
	var r3 := state.source_item_seq_to_string_state("{lead:1}", "pretty-lead")
	proof["write_text_carried"] = r3.get("ops")[1] == ["pretty_print", "{lead:1}"]
	proof["result_not_write_text"] = r3.get("result") == "pretty-lead"
	var r4 := state.source_item_seq_to_string_state("same", "same")
	proof["identical_texts"] = r4.get("result") == "same"
	var r5 := state.source_item_seq_to_string_state("{a:1,b:2}", "p")
	proof["write_leg_first"] = r5.get("ops")[0] == ["write", "ItemSeq"]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_ITEM_SEQ_TO_STRING_PROOF " + JSON.stringify(proof))
	get_tree().quit()
