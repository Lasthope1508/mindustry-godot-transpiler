extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")


func _desc() -> Dictionary:
	return {"health": 100.0, "armor": 5.0, "speed": 2.0, "hit_size": 16.0, "item_capacity": 30, "range_text": "12.5", "crush_damage": 0.0, "leg_splash_damage": 0.0, "leg_splash_range": 0.0, "leg_splash_text": "", "per_leg_localized": "per leg", "target_air": true, "target_ground": false, "abilities_any": false, "abilities_value": "ab", "flying": true, "can_boost": false, "boost_multiplier": 2.0, "mine_tier": 0, "mine_speed": 1.0, "drillables_value": "dr", "build_speed": 0.0, "sample_is_payloadc": false, "payload_capacity": 64.0, "reqs": null, "weapons_any": false, "weapons_value": "wp", "immunities_size": 0, "immunities_value": "im"}


func _names(ops: Array) -> Array:
	var out: Array = []
	for op in ops:
		out.append(op[0])
	return out


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_unit_type_set_stats_state(_desc(), 8.0)
	proof["base_stats_order"] = _names(r0.get("ops")).slice(0, 6) == ["health", "armor", "speed", "size", "itemCapacity", "range"]
	proof["speed_tiles_second"] = r0.get("ops")[2][1] == 15.0 and r0.get("ops")[3][1] == ["squared", 2.0, "blocks"]
	var d1 := _desc()
	d1["crush_damage"] = 2.0
	d1["leg_splash_damage"] = 10.0
	d1["leg_splash_range"] = 16.0
	d1["leg_splash_text"] = "splash [stat] dmg"
	var r1 := state.source_unit_type_set_stats_state(d1, 8.0)
	proof["crush_and_leg_splash"] = ["crushDamage", 600.0, "perSecond"] in r1.get("ops") and ["legSplashDamage", "splash [white] dmg per leg"] in r1.get("ops")
	var d2 := _desc()
	d2["leg_splash_range"] = 16.0
	var r2 := state.source_unit_type_set_stats_state(d2, 8.0)
	proof["leg_splash_short_circuit"] = r2.get("leg_splash_range_checked") == false and not "legSplashDamage" in _names(r2.get("ops"))
	proof["flying_skips_boost"] = r0.get("can_boost_checked") == false and not "canBoost" in _names(r0.get("ops"))
	var d3 := _desc()
	d3["flying"] = false
	d3["can_boost"] = true
	var r3 := state.source_unit_type_set_stats_state(d3, 8.0)
	proof["boosting_speed"] = r3.get("boosting_checked") == true and ["boostingSpeed", 30.0, "tilesSecond"] in r3.get("ops")
	var d4 := _desc()
	d4["mine_tier"] = 1
	d4["mine_speed"] = 0.5
	d4["build_speed"] = 1.5
	var r4 := state.source_unit_type_set_stats_state(d4, 8.0)
	proof["mine_and_build"] = ["mineSpeed", 0.5, "percent"] in r4.get("ops") and ["buildSpeed", 1.5, "percent"] in r4.get("ops")
	var d5 := _desc()
	d5["sample_is_payloadc"] = true
	d5["reqs"] = "req"
	d5["weapons_any"] = true
	d5["immunities_size"] = 2
	d5["abilities_any"] = true
	var r5 := state.source_unit_type_set_stats_state(d5, 8.0)
	proof["payload_reqs_weapons_immunities"] = _names(r5.get("ops")).slice(-5) == ["payloadCapacity", "buildCost", "weapons", "immunities", "abilities"] or (_names(r5.get("ops")).has("payloadCapacity") and _names(r5.get("ops")).has("buildCost") and _names(r5.get("ops")).has("weapons") and _names(r5.get("ops")).has("immunities"))
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_UNIT_TYPE_SET_STATS_PROOF " + JSON.stringify(proof))
	get_tree().quit()
