extends Node

const state := preload("res://src/game/SourceSchematicState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	proof["plain_text"] = state.source_schematic_steam_description_state("a base").get("steam_description") == "a base"
	proof["empty_default"] = state.source_schematic_steam_description_state("").get("steam_description") == ""
	proof["whitespace"] = state.source_schematic_steam_description_state(" a ").get("steam_description") == " a "
	proof["unicode"] = state.source_schematic_steam_description_state("mô tả").get("steam_description") == "mô tả"
	proof["delegate_op"] = state.source_schematic_steam_description_state("x").get("ops") == [["description"]]
	proof["null_value"] = state.source_schematic_steam_description_state(null).get("steam_description") == null
	proof["multiline"] = state.source_schematic_steam_description_state("a\nb").get("steam_description") == "a\nb"
	proof["long_text"] = state.source_schematic_steam_description_state("aaaaaaaaaaaaaaaaaaaa").get("steam_description").length() == 20
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_SCHEMATIC_STEAM_DESCRIPTION_PROOF " + JSON.stringify(proof))
	get_tree().quit()
