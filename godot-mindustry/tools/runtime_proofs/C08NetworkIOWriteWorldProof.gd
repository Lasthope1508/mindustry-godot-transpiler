extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var entries: Array = [
		{"name": "copper", "unlockable": true, "unlocked": true, "has_tech_node": true},
		{"name": "lead", "unlockable": true, "unlocked": false, "has_tech_node": true},
		{"name": "sand", "unlockable": false, "unlocked": true, "has_tech_node": true},
		{"name": "coal", "unlockable": true, "unlocked": true, "has_tech_node": false},
		{"name": "titanium", "unlockable": true, "unlocked": true, "has_tech_node": true},
	]
	var r0 := state.source_network_io_write_world_state(true, entries, ["stale"], "{\"rules\":1}", "{\"locales\":2}", {"name": "map"}, 7, 1.5, 123.25, 111, 222, 42, "player-desc", -1)
	proof["ops_order"] = r0.get("ops") == [["write_utf", "{\"rules\":1}"], ["write_utf", "{\"locales\":2}"], ["write_string_map", {"name": "map"}], ["write_int", 7], ["write_float", 1.5], ["write_double", 123.25], ["write_long", 111], ["write_long", 222], ["write_int", 42], ["player_write", "player-desc"], ["write_data_patches", false], ["write_content_header"], ["write_map"], ["write_team_blocks"], ["write_markers"], ["write_custom_chunks", true]] and r0.get("error") == null
	proof["campaign_researched_rebuild"] = r0.get("researched") == ["copper", "titanium"]
	proof["non_campaign_keeps_researched"] = state.source_network_io_write_world_state(false, entries, ["stale"], "r", "l", {}, 0, 0.0, 0.0, 0, 0, 1, "p", -1).get("researched") == ["stale"]
	proof["researched_filter"] = state.source_network_io_write_world_state(true, [], ["stale"], "r", "l", {}, 0, 0.0, 0.0, 0, 0, 1, "p", -1).get("researched") == []
	proof["data_patches_false_custom_true"] = r0.get("ops")[10] == ["write_data_patches", false] and r0.get("ops")[15] == ["write_custom_chunks", true]
	proof["player_id_before_player_write"] = r0.get("ops")[8] == ["write_int", 42] and r0.get("ops")[9] == ["player_write", "player-desc"]
	var rt := state.source_network_io_write_world_state(true, entries, ["stale"], "r", "l", {}, 0, 0.0, 0.0, 0, 0, 1, "p", 2)
	proof["throw_truncates_and_wraps"] = rt.get("ops").size() == 3 and rt.get("error") == "RuntimeException" and rt.get("researched") == ["copper", "titanium"]
	proof["wavetime_float32"] = state.source_network_io_write_world_state(false, [], [], "r", "l", {}, 0, 0.1, 0.0, 0, 0, 1, "p", -1).get("ops")[4][1] == PackedFloat32Array([0.1])[0]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_NETWORK_IO_WRITE_WORLD_PROOF " + JSON.stringify(proof))
	get_tree().quit()
