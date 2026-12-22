extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")


func base_desc() -> Dictionary:
	return {"hit_size": 6.0, "shadow_elevation": -1.0, "env_enabled": 1, "death_sound": "Sounds.unset", "wreck_sound": "Sounds.unset", "light_radius": -1.0, "auto_find_target": true, "flying_layer": -1.0, "clip_size": -1.0, "item_capacity": -1, "range": -1.0, "max_range": -1.0, "fog_radius": -1.0, "mine_range": 70.0, "mech_stride": -1.0, "segment_spacing": -1.0, "aim_dst": -1.0, "step_shake": -1.0, "engine_size": 0.0, "engine_offset": 0.0, "mine_beam_offset": -INF, "build_speed": -1.0, "mine_tier": 0}


func weapon() -> Dictionary:
	return {"use_attack_range": true, "range": 100.0, "rotate": true, "recoil_time": -1.0, "reload": 10.0, "mirror": false, "bullet_heals": false, "no_attack": false, "shoot_status_speed_multiplier": 1.0}


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_unit_type_init_state(base_desc(), [weapon()], [], [], [], [])
	proof["ground_defaults"] = r0.get("range") == 96.0 and r0.get("max_range") == 96.0 and r0.get("light_radius") == 60.0 and is_equal_approx(float(r0.get("clip_size")), 66.0) and r0.get("item_capacity") == 20 and r0.get("death_sound") == "Sounds.unitExplode1" and r0.get("single_target") == true and r0.get("commands") == ["UnitCommand.moveCommand"] and r0.get("default_command") == "UnitCommand.moveCommand" and r0.get("stances") == ["UnitStance.stop", "UnitStance.holdFire", "UnitStance.pursueTarget", "UnitStance.patrol", "UnitStance.ram"] and r0.get("ops")[0].get("op") == "super_init" and r0.get("ops")[-1].get("op") == "sample_constructor_get"
	var d1 := base_desc()
	d1["example_is_water_move"] = true
	var r1 := state.source_unit_type_init_state(d1, [weapon()], [], [], [], [])
	var op_names: Array = []
	for op in r1.get("ops"):
		op_names.append(op.get("op"))
	proof["water_preset"] = r1.get("naval") == true and r1.get("can_drown") == false and r1.get("emit_walk_sound") == false and r1.get("omni_movement") == false and r1.get("immunities_added") == ["StatusEffects.wet"] and is_equal_approx(float(r1.get("shadow_elevation")), 0.11) and op_names.find("init_path_type") == 3
	var d2 := base_desc()
	d2["flying"] = true
	var r2 := state.source_unit_type_init_state(d2, [weapon()], [], [], [], [])
	proof["flying_space_and_layer"] = r2.get("env_enabled") == 3 and r2.get("flying_layer") == 115.0 and not r2.get("stances").has("UnitStance.ram")
	var w3 := weapon()
	w3["mirror"] = true
	var r3 := state.source_unit_type_init_state(base_desc(), [w3], [], [], [], [])
	proof["mirror_weapons"] = r3.get("weapons").size() == 2 and r3.get("weapons")[0].get("recoil_time") == 20.0 and r3.get("weapons")[1].get("recoil_time") == 20.0 and r3.get("weapons")[0].get("reload") == 20.0 and r3.get("weapons")[0].get("other_side") == 1 and r3.get("weapons")[1].get("other_side") == 0 and r3.get("weapons")[1].get("flipped") == true and r3.get("single_target") == true
	var w4 := weapon()
	w4["use_attack_range"] = false
	var r4 := state.source_unit_type_init_state(base_desc(), [w4], [], [], [], [])
	proof["no_attack_weapon_mine_range"] = r4.get("range") == 70.0 and r4.get("max_range") == 70.0
	var d5 := base_desc()
	d5.merge({"death_sound": "Sounds.custom", "wreck_sound": "Sounds.custom2", "light_radius": 30.0, "flying_layer": 42.0, "clip_size": 99.0, "item_capacity": 7, "range": 50.0, "max_range": 60.0, "fog_radius": 9.0, "mech_stride": 3.0, "segment_spacing": 4.0, "aim_dst": 5.0, "step_shake": 2.0, "tread_effect": "custom", "mine_beam_offset": 1.5, "default_command": "UnitCommand.custom"}, true)
	var r5 := state.source_unit_type_init_state(d5, [weapon()], [], ["UnitCommand.custom"], ["UnitStance.custom"], [])
	proof["preset_values_kept"] = r5.get("death_sound") == "Sounds.custom" and r5.get("light_radius") == 30.0 and r5.get("flying_layer") == 42.0 and r5.get("clip_size") == 99.0 and r5.get("item_capacity") == 7 and r5.get("range") == 50.0 and r5.get("max_range") == 60.0 and r5.get("fog_radius") == 9.0 and r5.get("tread_effect") == "custom" and r5.get("mine_beam_offset") == 1.5 and r5.get("commands") == ["UnitCommand.custom"] and r5.get("stances") == ["UnitStance.custom"]
	var d6 := base_desc()
	d6.merge({"flying": true, "can_boost": true, "build_speed": 1.0, "mine_tier": 1, "example_is_payload": true, "allowed_in_payloads": true}, true)
	var w6 := weapon()
	w6["bullet_heals"] = true
	var r6 := state.source_unit_type_init_state(d6, [w6], [], [], [], [])
	proof["boost_flying_duplicate_commands"] = r6.get("commands") == ["UnitCommand.moveCommand", "UnitCommand.enterPayloadCommand", "UnitCommand.rebuildCommand", "UnitCommand.assistCommand", "UnitCommand.mineCommand", "UnitCommand.repairCommand", "UnitCommand.rebuildCommand", "UnitCommand.assistCommand", "UnitCommand.mineCommand", "UnitCommand.loadUnitsCommand", "UnitCommand.loadBlocksCommand", "UnitCommand.unloadPayloadCommand", "UnitCommand.loopPayloadCommand"] and r6.get("can_heal") == true and r6.get("stances").has("UnitStance.boost")
	var d7 := base_desc()
	d7["hit_size"] = 30.0
	var r7 := state.source_unit_type_init_state(d7, [weapon()], [], [], [], [])
	proof["big_hit_sounds_and_capacity"] = r7.get("death_sound") == "Sounds.unitExplode3" and r7.get("wreck_sound") == "Sounds.wreckFallBig" and r7.get("item_capacity") == 120 and r7.get("step_shake") == 2.0 and r7.get("mech_step_particles") == true and is_equal_approx(float(r7.get("light_radius")), 69.0) and is_equal_approx(float(r7.get("fog_radius")), 21.75)
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_UNIT_TYPE_INIT_PROOF " + JSON.stringify(proof))
	get_tree().quit()
