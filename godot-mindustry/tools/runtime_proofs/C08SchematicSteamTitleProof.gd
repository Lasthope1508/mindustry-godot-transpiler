extends Node

const state := preload("res://src/game/SourceSchematicState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	proof["plain_name"] = state.source_schematic_steam_title_state("copper base").get("steam_title") == "copper base"
	proof["unknown_default"] = state.source_schematic_steam_title_state("unknown").get("steam_title") == "unknown"
	proof["empty_name"] = state.source_schematic_steam_title_state("").get("steam_title") == ""
	proof["whitespace"] = state.source_schematic_steam_title_state(" a ").get("steam_title") == " a "
	proof["unicode"] = state.source_schematic_steam_title_state("cơ sở").get("steam_title") == "cơ sở"
	proof["delegate_op"] = state.source_schematic_steam_title_state("x").get("ops") == [["name"]]
	proof["null_value"] = state.source_schematic_steam_title_state(null).get("steam_title") == null
	proof["long_name"] = state.source_schematic_steam_title_state("aaaaaaaaaaaaaaaaaaaa").get("steam_title").length() == 20
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_SCHEMATIC_STEAM_TITLE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
