extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_network_io_load_world_state("{\"rules\":1}", "{\"locales\":2}", {"name": "map"}, 7, 1.5, 123.25, 111, 222, 42, -1)
	proof["ops_order"] = r0.get("ops") == [["time_clear"], ["read_rules_utf", "{\"rules\":1}"], ["read_map_locales_utf", "{\"locales\":2}"], ["read_string_map", {"name": "map"}], ["read_wave", 7], ["read_wavetime", 1.5], ["read_tick", 123.25], ["read_seed0", 111], ["read_seed1", 222], ["groups_clear"], ["read_player_id", 42], ["player_reset"], ["player_read"], ["assign_player_id", 42], ["player_add"], ["read_data_patches"], ["read_content_header"], ["read_map", "world.context"], ["read_team_blocks"], ["read_markers"], ["read_custom_chunks"], ["set_temporary_mapper", null]] and r0.get("error") == null
	proof["finally_clears_mapper"] = r0.get("temporary_mapper_cleared") == true and r0.get("ops").back() == ["set_temporary_mapper", null]
	var rt := state.source_network_io_load_world_state("r", "l", {}, 1, 0.0, 0.0, 0, 0, 9, 3)
	proof["throw_still_finally"] = rt.get("error") == "RuntimeException" and rt.get("temporary_mapper_cleared") == true and rt.get("ops").back() == ["set_temporary_mapper", null] and rt.get("ops").size() == 5
	proof["player_id_assigned_after_read"] = r0.get("ops")[10] == ["read_player_id", 42] and r0.get("ops")[12] == ["player_read"] and r0.get("ops")[13] == ["assign_player_id", 42] and r0.get("state").get("player_id") == 42
	proof["state_fields"] = r0.get("state") == {"rules_utf": "{\"rules\":1}", "map_locales_utf": "{\"locales\":2}", "map_tags": {"name": "map"}, "wave": 7, "wavetime": 1.5, "tick": 123.25, "seed0": 111, "seed1": 222, "player_id": 42}
	proof["read_map_world_context"] = r0.get("ops")[17] == ["read_map", "world.context"]
	var rp := state.source_network_io_load_world_state("r", "l", {}, 1, 0.0, 0.0, 0, 0, 9, 12)
	proof["throw_before_assign_keeps_null_id"] = rp.get("state").get("player_id") == null and rp.get("error") == "RuntimeException"
	proof["wavetime_float32"] = state.source_network_io_load_world_state("r", "l", {}, 0, 0.1, 0.0, 0, 0, 1, -1).get("state").get("wavetime") == PackedFloat32Array([0.1])[0]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_NETWORK_IO_LOAD_WORLD_PROOF " + JSON.stringify(proof))
	get_tree().quit()
