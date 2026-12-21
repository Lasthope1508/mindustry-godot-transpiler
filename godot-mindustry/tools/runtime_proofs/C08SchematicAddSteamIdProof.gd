extends Node

const state := preload("res://src/game/SourceSchematicState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var sch := {"schematic": true}
	var t0 := {"name": "a"}
	var r0 := state.source_schematic_add_steam_id_state(t0, "42", sch)
	proof["add_new"] = r0.get("tags").get("steamid") == "42" and r0.get("overwritten") == false
	var r1 := state.source_schematic_add_steam_id_state({"steamid": "1"}, "2", sch)
	proof["overwrite"] = r1.get("tags").get("steamid") == "2" and r1.get("overwritten") == true
	proof["null_id"] = state.source_schematic_add_steam_id_state({}, null, sch).get("tags").has("steamid")
	proof["empty_id"] = state.source_schematic_add_steam_id_state({}, "", sch).get("tags").get("steamid") == ""
	proof["other_tags_preserved"] = r0.get("tags").get("name") == "a"
	proof["ops_order"] = r0.get("ops").size() == 2 and r0.get("ops")[0][0] == "put" and r0.get("ops")[1][0] == "save_changes"
	proof["original_unchanged"] = not t0.has("steamid")
	proof["schematic_identity"] = is_same(r0.get("ops")[1][1], sch)
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_SCHEMATIC_ADD_STEAM_ID_PROOF " + JSON.stringify(proof))
	get_tree().quit()
