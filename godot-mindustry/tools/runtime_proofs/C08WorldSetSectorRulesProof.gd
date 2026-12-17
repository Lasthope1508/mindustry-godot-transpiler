extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _content(cname: String, ordinal: int, cid: int) -> Dictionary:
	return {"name": cname, "type_ordinal": ordinal, "id": cid}


func _ready() -> void:
	var proof: Dictionary = {}
	var copper := _content("copper", 0, 0)
	var lead := _content("lead", 0, 1)
	var water := _content("water", 4, 0)
	var scrap := _content("scrap", 0, 5)
	var sector := {"preset_name": null, "planet_name": "Serpulo", "sector_id": 15, "land_cloud_color": "cloud", "default_env": 7, "planet": "serpulo"}
	var tiles: Array = [
		{"darkness": 3.0, "block_static": true, "floor_item": copper, "overlay_item": lead, "wall_drop": scrap, "floor_liquid": water},
		{"darkness": 2.9, "block_static": false, "floor_item": copper, "overlay_item": lead, "wall_drop": scrap, "floor_liquid": water},
		{"darkness": 0.0, "block_static": true, "floor_item": lead, "overlay_item": copper, "wall_drop": null, "floor_liquid": water},
		{"darkness": 0.0, "block_static": true, "floor_item": copper, "overlay_item": null, "wall_drop": null, "floor_liquid": null},
	]
	var r := state.source_world_set_sector_rules_state(sector, true, tiles, true)
	var preset_sector := sector.duplicate()
	preset_sector["preset_name"] = "Ground Zero"
	var rp := state.source_world_set_sector_rules_state(preset_sector, false, [], false)
	proof["map_name_branches"] = r.get("map_name") == "Serpulo; Sector 15" and rp.get("map_name") == "Ground Zero"
	proof["darkness_skip"] = r.get("skipped_dark") == 1 and r.get("content_seen")[0] == scrap
	proof["content_collect_rules"] = r.get("content_seen") == [scrap, lead, copper, water]
	proof["resources_sort_dedupe"] = r.get("resources") == [copper, lead, scrap, water] and rp.get("resources").is_empty()
	proof["limit_area_restore"] = r.get("limit_map_area") == true and rp.get("limit_map_area") == false
	proof["planet_fields_apply_save"] = r.get("cloud_color") == "cloud" and r.get("env") == 7 and r.get("apply_rules_generate") == false and rp.get("apply_rules_generate") == true
	proof["ops_order"] = r.get("ops")[0] == ["map_new", "Serpulo; Sector 15"] and r.get("ops")[2] == ["add_weather", sector] and r.get("ops").has(["apply_rules", false])
	proof["save_info_branch"] = r.get("save_info_called") == true and r.get("ops").has(["save_info"]) and rp.get("save_info_called") == false and not rp.get("ops").has(["save_info"])
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldSetSectorRulesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
