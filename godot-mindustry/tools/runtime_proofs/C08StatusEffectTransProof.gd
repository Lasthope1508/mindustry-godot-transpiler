extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var h1 := {"kind": "h1"}
	var h2 := {"kind": "h2"}
	var r0 := state.source_status_effect_trans_state({}, "burning", h1)
	proof["put_new"] = is_same(r0.get("transitions").get("burning"), h1)
	proof["not_overwritten"] = r0.get("overwritten") == false
	proof["put_op"] = r0.get("ops") == [["put", "burning", h1]]
	var r1 := state.source_status_effect_trans_state({"burning": h1}, "burning", h2)
	proof["overwrite"] = is_same(r1.get("transitions").get("burning"), h2) and r1.get("overwritten") == true
	var inp: Dictionary = {"wet": h1}
	var r2 := state.source_status_effect_trans_state(inp, "burning", h2)
	proof["other_entry_kept"] = is_same(r2.get("transitions").get("wet"), h1) and r2.get("transitions").size() == 2
	proof["input_not_mutated"] = inp.size() == 1
	var r3 := state.source_status_effect_trans_state({}, "burning", null)
	proof["null_handler_stored"] = r3.get("transitions").has("burning") and r3.get("transitions").get("burning") == null
	var r4 := state.source_status_effect_trans_state({}, null, h1)
	proof["null_effect_key"] = is_same(r4.get("transitions").get(null), h1)
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_STATUS_EFFECT_TRANS_PROOF " + JSON.stringify(proof))
	get_tree().quit()
