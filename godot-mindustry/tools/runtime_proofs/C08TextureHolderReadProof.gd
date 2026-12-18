extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var content := {"kind": "content", "name": "copper"}
	var building := {"kind": "building", "pos": 12345}
	# string branch wins over content/building when all keys present.
	var r0 := state.source_map_objectives_texture_holder_read_state({"string": "router", "content": "copper", "building": 7}, content, building)
	proof["string_branch_wins"] = r0.get("branch") == "string" and r0.get("value") == {"kind": "string", "text": "router"}
	# content branch resolves through the byName descriptor result.
	var r1 := state.source_map_objectives_texture_holder_read_state({"content": "copper", "building": 7}, content, building)
	proof["content_branch"] = r1.get("branch") == "content" and r1.get("value") == content and r1.get("content_name") == "copper"
	# building branch resolves through the world.build descriptor result.
	var r2 := state.source_map_objectives_texture_holder_read_state({"building": 7}, content, building)
	proof["building_branch"] = r2.get("branch") == "building" and r2.get("value") == building and r2.get("building_pos") == 7
	# no known key defaults to the white string.
	var r3 := state.source_map_objectives_texture_holder_read_state({"other": 1}, content, building)
	proof["default_white"] = r3.get("branch") == "default" and r3.get("value") == {"kind": "string", "text": "white"}
	# byName may return null: value becomes null, no fallback.
	var r4 := state.source_map_objectives_texture_holder_read_state({"content": "nope"}, null, building)
	proof["content_null_value"] = r4.get("branch") == "content" and r4.get("value") == null
	# world.build may return null likewise.
	var r5 := state.source_map_objectives_texture_holder_read_state({"building": 9}, content, null)
	proof["building_null_value"] = r5.get("branch") == "building" and r5.get("value") == null
	# has() checks short-circuit in Java branch order.
	proof["short_circuit_flags"] = r0.get("content_checked") == false and r0.get("building_checked") == false and r1.get("content_checked") == true and r1.get("building_checked") == false and r2.get("building_checked") == true and r3.get("content_checked") == true and r3.get("building_checked") == true
	# the Json parameter is unused in Java; result depends only on jsonData.
	var r6 := state.source_map_objectives_texture_holder_read_state({}, content, building)
	proof["json_param_ignored"] = r6.get("branch") == "default" and r6.get("value") == {"kind": "string", "text": "white"}
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_TEXTURE_HOLDER_READ_PROOF " + JSON.stringify(proof))
	get_tree().quit()
