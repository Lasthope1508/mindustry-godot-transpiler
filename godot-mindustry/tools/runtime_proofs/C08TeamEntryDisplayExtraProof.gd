extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")

func _run(over: Dictionary) -> Dictionary:
	var d := {"table": "table_token", "name": "crux", "chain_throws": false}
	d.merge(over, true)
	return state.source_team_entry_display_extra_state(d["table"], d["name"], d["chain_throws"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["text_bundle_key_built"] = r1.get("text") == "@team.crux.log" and r1.get("thrown_error") == null
	var r2 := _run({"name": null})
	proof["name_null_becomes_null_text"] = r2.get("text") == "@team.null.log" and r2.get("thrown_error") == null
	proof["ops_chain_order_exact"] = r1.get("ops") == [["add", "@team.crux.log"], ["pad", 6], ["pad_top", 20], ["width", 400.0], ["wrap"], ["fill_x"]]
	proof["pad_values_exact"] = r1.get("ops")[1] == ["pad", 6] and r1.get("ops")[2] == ["pad_top", 20]
	proof["width_float_400"] = r1.get("ops")[3] == ["width", 400.0] and typeof(r1.get("ops")[3][1]) == TYPE_FLOAT
	var r3 := _run({"table": null})
	proof["table_null_throws_at_add"] = r3.get("thrown_error") == "NullPointerException" and r3.get("thrown_stage") == "table_add" and r3.get("ops") == []
	proof["table_null_text_still_built"] = r3.get("text") == "@team.crux.log"
	var r4 := _run({"chain_throws": true})
	proof["chain_throws_after_add"] = r4.get("ops") == [["add", "@team.crux.log"]] and r4.get("thrown_error") == "ChainThrow" and r4.get("thrown_stage") == "table_chain"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_TEAM_ENTRY_DISPLAY_EXTRA_PROOF " + JSON.stringify(proof))
	get_tree().quit()
