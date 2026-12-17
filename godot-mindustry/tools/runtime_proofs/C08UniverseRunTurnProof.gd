extends Node

const state := preload("res://src/game/SourceUniverseState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _sector(id: int) -> Dictionary:
	return {"id": id, "has_base": true, "being_played": false, "attacked": false, "last_imported": {}, "destination": null, "export": {}, "production": {}, "items": {}, "storage_capacity": 100, "import_rate_cache_present": false, "minutes_captured": 30.0, "has_spawns": false, "near": [], "chance_result": false, "random_2_4": 2, "win_wave": 10, "wave": 3, "state_wave": 7, "net_server": false}


func _ready() -> void:
	var proof: Dictionary = {}
	var src := _sector(1)
	src["last_imported"] = {"copper": 5}
	src["export"] = {"copper": 0.5}
	src["destination"] = {"id": 2, "has_base": true, "planet": "serpulo"}
	var dst := _sector(2)
	dst["items"] = {"copper": 90}
	dst["production"] = {"copper": 1.0}
	var attacked := _sector(3)
	attacked["attacked"] = true
	attacked["minutes_captured"] = 99.0
	var ctx := {"turn": 4, "turn_duration": 7200.0, "current_planet": "serpulo", "current_update_group": [], "planets": [{"name": "serpulo", "update_group": [], "legacy_launch_pads": true, "sector_invasion": false, "sectors": [src, dst, attacked]}, {"name": "erekir", "update_group": [], "legacy_launch_pads": false, "sector_invasion": false, "sectors": [_sector(9)]}, {"name": "tantros", "update_group": ["serpulo"], "legacy_launch_pads": false, "sector_invasion": false, "sectors": []}]}
	var result := state.source_universe_run_turn_state(ctx)
	proof["turn_and_seconds"] = result.get("turn") == 5 and result.get("new_seconds_passed") == 120
	proof["planet_skip_groups"] = result.get("skipped_planets") == ["erekir"] and result.get("planets")[2].get("sectors").is_empty()
	var sectors: Array = result.get("planets")[0].get("sectors")
	proof["legacy_clear_export"] = sectors[0].get("last_imported").is_empty() and result.get("transfers")[0].get("items").get("copper") == 60 and sectors[1].get("last_imported").get("copper") == 60
	proof["production_cap_negative"] = sectors[1].get("items").get("copper") == 100
	var cap_src := _sector(1)
	cap_src["items"] = {"copper": 0}
	cap_src["production"] = {"copper": -1.0}
	cap_src["export"] = {"copper": 2.0}
	cap_src["last_imported"] = {"copper": 120}
	var exporter := _sector(7)
	exporter["export"] = {"copper": 1.0}
	exporter["destination"] = {"id": 1, "has_base": true, "planet": "serpulo"}
	var cap_ctx := {"turn": 0, "turn_duration": 7200.0, "current_planet": null, "planets": [{"name": "serpulo", "update_group": [], "legacy_launch_pads": true, "sector_invasion": false, "sectors": [cap_src, exporter]}]}
	var capped := state.source_universe_run_turn_state(cap_ctx)
	var cap_sector: Dictionary = capped.get("planets")[0].get("sectors")[0]
	proof["export_cap_import"] = cap_sector.get("export").get("copper") == 1.0 and cap_sector.get("items").get("copper") == 0
	proof["attacked_frozen"] = sectors[2].get("minutes_captured") == 0.0
	var inv := _sector(5)
	inv["being_played"] = true
	inv["has_spawns"] = true
	inv["near"] = [{"has_enemy_base": true, "has_base": false, "preset_present": false, "preset_require_unlock": false}]
	inv["chance_result"] = true
	inv["net_server"] = true
	var inv_ctx := {"turn": 0, "turn_duration": 7200.0, "current_planet": "serpulo", "current_update_group": [], "planets": [{"name": "serpulo", "update_group": [], "legacy_launch_pads": false, "sector_invasion": true, "sectors": [inv]}]}
	var invaded := state.source_universe_run_turn_state(inv_ctx)
	proof["invasion_played_sector"] = invaded.get("rules").get("win_wave") == 20 and invaded.get("rules").get("waves") == true and invaded.get("ops").has("call_set_rules") and invaded.get("events").has("sector_invasion")
	var inv2 := _sector(6)
	inv2["has_spawns"] = true
	inv2["near"] = [{"has_enemy_base": true, "has_base": false, "preset_present": true, "preset_require_unlock": true}]
	inv2["chance_result"] = true
	var inv2_ctx := {"turn": 0, "turn_duration": 7200.0, "current_planet": "serpulo", "current_update_group": [], "planets": [{"name": "serpulo", "update_group": [], "legacy_launch_pads": false, "sector_invasion": true, "sectors": [inv2]}]}
	var invaded2 := state.source_universe_run_turn_state(inv2_ctx)
	proof["invasion_unplayed_and_event_save"] = invaded2.get("chance_checked").is_empty() and invaded2.get("events") == ["turn"] and invaded2.get("save_called") == true and result.get("events").has("turn")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UniverseRunTurnProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
