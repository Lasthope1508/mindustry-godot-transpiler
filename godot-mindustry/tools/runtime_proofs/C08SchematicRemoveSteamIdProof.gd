extends Node

const state := preload("res://src/game/SourceSchematicState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var sch := {"schematic": true}
	var t0 := {"steamid": "42", "name": "a"}
	var r0 := state.source_schematic_remove_steam_id_state(t0, sch)
	proof["remove_present"] = not r0.get("tags").has("steamid") and r0.get("removed") == true
	var r1 := state.source_schematic_remove_steam_id_state({}, sch)
	proof["remove_absent_still_saves"] = r1.get("removed") == false and r1.get("ops").size() == 2
	proof["other_tags_preserved"] = r0.get("tags").get("name") == "a"
	proof["ops_order"] = r0.get("ops")[0][0] == "remove" and r0.get("ops")[1][0] == "save_changes"
	proof["original_unchanged"] = t0.has("steamid")
	proof["schematic_identity"] = is_same(r0.get("ops")[1][1], sch)
	proof["null_value_removed"] = state.source_schematic_remove_steam_id_state({"steamid": null}, sch).get("removed") == true
	proof["case_sensitive_key"] = state.source_schematic_remove_steam_id_state({"steamID": "1"}, sch).get("tags").has("steamID")
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_SCHEMATIC_REMOVE_STEAM_ID_PROOF " + JSON.stringify(proof))
	get_tree().quit()
