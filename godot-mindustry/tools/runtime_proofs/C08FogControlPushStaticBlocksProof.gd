extends Node

const state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var b1: Dictionary = {"has_fog_radius": true, "team_id": 1, "tile_x": 3, "tile_y": 4, "fog_radius": 2.5}
	var b2: Dictionary = {"has_fog_radius": true, "team_id": 2, "tile_x": 5, "tile_y": 6, "fog_radius": 2.49}
	var r0: Dictionary = state.source_fog_control_push_static_blocks_state(true, {}, false, [b1, b2], true, false, 1, [])
	proof["push_creates_fog_and_teams"] = r0.get("fog_present") == true and r0.get("created_teams") == [1, 2] and r0.get("fog").has(1) and r0.get("fog").has(2)
	var b3: Dictionary = {"has_fog_radius": false, "team_id": 7, "tile_x": 0, "tile_y": 0, "fog_radius": 9.0}
	var r1: Dictionary = state.source_fog_control_push_static_blocks_state(true, {}, false, [b3], true, false, 1, [])
	proof["push_skips_no_radius_flag"] = r1.get("created_teams") == [] and r1.get("pushed_events") == [] and r1.get("static_events") == []
	var ev0: int = r0.get("pushed_events")[0]
	var ev1: int = r0.get("pushed_events")[1]
	proof["push_event_packed"] = (ev0 & 0xFFFF) == 3 and ((ev0 >> 16) & 0xFFFF) == 4 and ((ev0 >> 32) & 0xFFFF) == 3 and ((ev0 >> 48) & 0xFF) == 1 and ((ev1 >> 32) & 0xFFFF) == 2
	proof["push_initial_skips_render"] = r0.get("handled") == [false, false] and r0.get("static_events").size() == 2
	var r4: Dictionary = state.source_fog_control_push_static_blocks_state(false, {}, false, [b1], true, false, 1, [])
	proof["push_noninitial_handled_player"] = r4.get("handled") == [true]
	var r5: Dictionary = state.source_fog_control_push_static_blocks_state(false, {}, false, [b1], false, false, 1, [99])
	proof["push_static_fog_off_still_creates"] = r5.get("created_teams") == [1] and r5.get("static_events") == [99] and r5.get("handled") == [false]
	var r6: Dictionary = state.source_fog_control_push_static_blocks_state(true, {1: {"static_data": [true]}}, true, [b1], true, false, 1, [])
	proof["push_existing_team_not_recreated"] = r6.get("created_teams") == [] and r6.get("fog").get(1).get("static_data") == [true]
	var r7: Dictionary = state.source_fog_control_push_static_blocks_state(false, {}, false, [b1], true, true, 1, [])
	proof["push_headless_no_handle"] = r7.get("handled") == [false] and r7.get("static_events").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FogControlPushStaticBlocksProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
