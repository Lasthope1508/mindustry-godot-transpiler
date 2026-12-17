extends Node

const state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var base := {"fog_present": false, "fog": {}, "static_fog": true, "loaded_static": false, "static_thread_present": false, "dynamic_thread_present": false, "dynamic_event_queue": [9], "dynamic_events": [], "static_events": [], "rules_fog": true, "headless": false, "build_size": 12, "last_entity_update_index": 11, "ww": 10, "just_loaded": true, "teams": []}
	var created := state.source_fog_control_update_state(base)
	proof["creates_fog_threads_static"] = created.get("fog_present") == true and created.get("loaded_static") == true and created.get("static_thread").get("priority") == 4 and created.get("static_thread").get("daemon") == true and created.get("dynamic_thread").get("name") == "DynamicFogThread" and created.get("ops").has("push_static_blocks")
	proof["build_chunk_wrap"] = created.get("visited_builds") == [11, 0] and created.get("last_entity_update_index") == 1
	var team_ctx := base.duplicate(true)
	team_ctx["fog_present"] = true
	team_ctx["loaded_static"] = true
	team_ctx["static_thread_present"] = true
	team_ctx["dynamic_thread_present"] = true
	team_ctx["build_size"] = 0
	team_ctx["teams"] = [{"team_id": 1, "only_ai": true, "units": [{"tile_x": 1, "tile_y": 1, "fog_radius": 5.0, "last_fog_pos": -1}]}, {"team_id": 2, "only_ai": false, "units": [{"tile_x": 1, "tile_y": 2, "fog_radius": 0.0, "last_fog_pos": -1}, {"tile_x": 3, "tile_y": 2, "fog_radius": 4.9, "last_fog_pos": 23}, {"tile_x": 4, "tile_y": 2, "fog_radius": 4.9, "last_fog_pos": -1}], "flagged_builds": [{"tile_x": 5, "tile_y": 5, "fog_radius": 2.5, "team_id": 2}], "time_since_ms": 40, "now_ms": 1000}]
	var teams := state.source_fog_control_update_state(team_ctx)
	proof["ai_team_skipped_units"] = not teams.get("fog").has(1) and teams.get("created_teams") == [2] and teams.get("pushed_events").size() == 1 and (teams.get("pushed_events")[0] >> 32 & 0xFFFF) == 4
	proof["flush_interval_strict"] = teams.get("flushed_teams").is_empty() and teams.get("dynamic_events").is_empty()
	var flush_ctx := team_ctx.duplicate(true)
	flush_ctx["teams"][1]["time_since_ms"] = 41
	var flushed := state.source_fog_control_update_state(flush_ctx)
	proof["dynamic_flush_just_loaded"] = flushed.get("flushed_teams") == [2] and flushed.get("dynamic_events").size() == 3 and flushed.get("dynamic_event_queue").is_empty() and flushed.get("just_loaded") == false and flushed.get("ops").has("notify_dynamic")
	proof["static_notify_short_circuit"] = flushed.get("ops").has("notify_static") and created.get("static_size_checked") == true
	var neg_ctx := base.duplicate(true)
	neg_ctx["last_entity_update_index"] = -1
	var neg := state.source_fog_control_update_state(neg_ctx)
	proof["negative_index_throws"] = neg.get("throws") == true and neg.get("visited_builds").is_empty()
	var off_ctx := base.duplicate(true)
	off_ctx["rules_fog"] = false
	off_ctx["static_fog"] = false
	var off := state.source_fog_control_update_state(off_ctx)
	proof["short_circuit_flags"] = off.get("headless_checked") == false and off.get("build_size_checked") == false and off.get("static_size_checked") == false and off.get("visited_builds").is_empty()
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FogControlUpdateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
