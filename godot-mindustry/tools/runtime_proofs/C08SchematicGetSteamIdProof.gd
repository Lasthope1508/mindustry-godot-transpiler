extends Node

const state := preload("res://src/game/SourceSchematicState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	proof["present"] = state.source_schematic_get_steam_id_state({"steamid": "12345"}).get("steam_id") == "12345"
	proof["absent_null"] = state.source_schematic_get_steam_id_state({}).get("steam_id") == null
	proof["empty_string"] = state.source_schematic_get_steam_id_state({"steamid": ""}).get("steam_id") == ""
	proof["other_keys_ignored"] = state.source_schematic_get_steam_id_state({"name": "x", "steamid": "9"}).get("steam_id") == "9"
	proof["case_sensitive_key"] = state.source_schematic_get_steam_id_state({"steamID": "9"}).get("steam_id") == null
	proof["null_value"] = state.source_schematic_get_steam_id_state({"steamid": null}).get("steam_id") == null
	proof["whitespace_preserved"] = state.source_schematic_get_steam_id_state({"steamid": " 42 "}).get("steam_id") == " 42 "
	proof["numeric_text"] = state.source_schematic_get_steam_id_state({"steamid": "007"}).get("steam_id") == "007"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_SCHEMATIC_GET_STEAM_ID_PROOF " + JSON.stringify(proof))
	get_tree().quit()
