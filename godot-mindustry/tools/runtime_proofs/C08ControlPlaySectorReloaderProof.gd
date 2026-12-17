extends Node

const state := preload("res://src/game/SourceGameHeadlessState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _sector() -> Dictionary:
	return {"preset_present": true, "save": "slot1", "planet_clear_on_lose": false, "campaign_clear_on_lose": false, "info_has_core": true, "spawn_position": 42, "sector_data_matches": true, "land_cloud_color": "cloud", "default_core": "coreShard"}


func _ready() -> void:
	var proof: Dictionary = {}
	var sector := _sector()
	var playing := state.source_control_play_sector_reloader_state("origin", sector, "reloader", {"current_save_present": true, "is_game": true, "cores_empty": false})
	var no_game := state.source_control_play_sector_reloader_state("origin", sector, "reloader", {"current_save_present": true, "is_game": false, "cores_empty": false})
	proof["current_save_guard"] = playing.get("ops").has(["current_save"]) and playing.get("ops").has(["reset_save"]) and not no_game.get("ops").has(["current_save"])
	proof["preset_unlock_and_hide"] = playing.get("ops").has(["preset_quiet_unlock"]) and playing.get("ops").count(["planet_hide"]) == 2 and playing.get("ops").has(["set_last_sector", sector])
	var planet_clear := _sector()
	planet_clear["planet_clear_on_lose"] = true
	planet_clear["campaign_clear_on_lose"] = true
	var pc := state.source_control_play_sector_reloader_state("origin", planet_clear, "reloader", {"cores_empty": false})
	var campaign_clear := _sector()
	campaign_clear["campaign_clear_on_lose"] = true
	var cc := state.source_control_play_sector_reloader_state("origin", campaign_clear, "reloader", {"cores_empty": false})
	proof["clear_save_short_circuit"] = pc.get("clear_save") == true and pc.get("ops").has(["clear_save_evaluated", 1]) and cc.get("clear_save") == true and cc.get("ops").has(["clear_save_evaluated", 2]) and playing.get("ops").has(["clear_save_evaluated", 2])
	proof["slot_load_playing"] = playing.get("branch") == "slot_playing" and playing.get("ops").has(["slot_load", sector]) and playing.get("ops").has(["slot_set_autosave", true]) and playing.get("ops").has(["state_playing"]) and playing.get("ops").has(["reloader_end"])
	var no_slot := _sector()
	no_slot["save"] = null
	var fresh := state.source_control_play_sector_reloader_state("origin", no_slot, "reloader", {})
	var mismatch := _sector()
	mismatch["sector_data_matches"] = false
	var mismatch_r := state.source_control_play_sector_reloader_state("origin", mismatch, "reloader", {"cores_empty": true})
	var zero_spawn := _sector()
	zero_spawn["spawn_position"] = 0
	var zero_r := state.source_control_play_sector_reloader_state("origin", zero_spawn, "reloader", {"cores_empty": true})
	proof["new_sector_fallbacks"] = fresh.get("branch") == "play_new_sector" and fresh.get("ops").has(["play_new_sector", "origin", no_slot, "reloader"]) and mismatch_r.get("branch") == "play_new_sector" and zero_r.get("branch") == "play_new_sector"
	var spawn_null := state.source_control_play_sector_reloader_state("origin", sector, "reloader", {"cores_empty": true, "spawn_tile_present": false})
	proof["spawn_null_early_return"] = spawn_null.get("returned_early") == true and spawn_null.get("ops").count(["planet_hide"]) == 1 and spawn_null.get("ops").has(["play_new_sector", "origin", sector, "reloader"])
	var build_ok := {"name": "b1", "tile_present": true, "tile_build_present": false, "valid_place": true, "power_present": true, "valid": true}
	var build_blocked := {"name": "b2", "tile_present": true, "tile_build_present": true, "valid_place": true, "power_present": false, "valid": false}
	var derelict_ok := {"name": "d1", "tile_present": true, "tile_build_present": false, "valid_place": true}
	var plan_carry := {"x": 1, "y": 2, "block": "wall", "build_present": false}
	var plan_same := {"x": 3, "y": 4, "block": "wall", "build_present": true, "build_block": "wall", "build_tile_x": 3, "build_tile_y": 4, "build_team_is_wave": false}
	var plan_wave := {"x": 5, "y": 6, "block": "wall", "build_present": true, "build_block": "wall", "build_tile_x": 5, "build_tile_y": 6, "build_team_is_wave": true}
	var repop := state.source_control_play_sector_reloader_state("origin", sector, "reloader", {"cores_empty": true, "spawn_tile_present": true, "generated_derelicts": ["g1"], "previous_derelicts": [derelict_ok], "previous_buildings": [build_ok, build_blocked], "previous_plans": [plan_carry, plan_same, plan_wave]})
	proof["damage_repopulate"] = repop.get("branch") == "damage_repopulate" and repop.get("ops").has(["spawn_set_block", "coreShard", 42]) and repop.get("ops").has(["sector_damage_apply", 1.0]) and repop.get("ops").has(["generated_derelict_remove", "g1"]) and repop.get("ops").has(["derelict_set_block", derelict_ok]) and repop.get("ops").has(["power_graph_reset", build_ok]) and repop.get("ops").has(["building_change_team_derelict", build_ok]) and not repop.get("ops").has(["building_set_block", build_blocked]) and repop.get("ops").has(["building_update_proximity", build_ok]) and repop.get("ops").has(["post_minimap_update_all"])
	proof["plan_carry_condition"] = repop.get("ops").has(["plan_carry", plan_carry]) and not repop.get("ops").has(["plan_carry", plan_same]) and repop.get("ops").has(["plan_carry", plan_wave])
	var corrupted := state.source_control_play_sector_reloader_state("origin", sector, "reloader", {"load_throws": true, "error": "bad"})
	proof["save_exception_recovery"] = corrupted.get("branch") == "save_exception" and corrupted.get("sector_save") == null and corrupted.get("ops").has(["run_task", 10.0, "@save.corrupted"]) and corrupted.get("ops").has(["slot_delete"]) and corrupted.get("ops").has(["play_sector", "origin", sector]) and corrupted.get("ops").count(["planet_hide"]) == 2
	var bypass := state.source_control_play_sector_reloader_state("origin", sector, "reloader", {"clear_sectors": true})
	var clear_no_core := _sector()
	clear_no_core["planet_clear_on_lose"] = true
	clear_no_core["info_has_core"] = false
	var clear_r := state.source_control_play_sector_reloader_state("origin", clear_no_core, "reloader", {})
	proof["clear_sectors_bypass"] = bypass.get("branch") == "play_new_sector" and not bypass.get("ops").has(["slot_load", sector]) and clear_r.get("branch") == "play_new_sector"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ControlPlaySectorReloaderProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
