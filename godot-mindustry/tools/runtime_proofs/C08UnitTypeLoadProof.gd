extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")


func _desc() -> Dictionary:
	return {"parts": ["p1", "p2"], "weapons": ["w1"], "tread_found": true, "tread_rects_length": 2, "tread_frames": 3, "square_shape": false, "hit_size": 20.0, "settings_present": true, "linear_setting": true, "segments": 2, "region_width": 30.0, "clip_size": 50.0, "full_icon": "full"}


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_unit_type_load_state(_desc(), "dagger")
	proof["super_parts_weapons_order"] = r0.get("ops").slice(0, 4) == [["super_load"], ["part_load", "p1", "dagger"], ["part_load", "p2", "dagger"], ["weapon_load", "w1"]]
	var reg: Dictionary = r0.get("regions")
	proof["region_names"] = reg.get("region") == "dagger" and reg.get("leg_region") == "dagger-leg" and reg.get("item_circle_region") == "ring-item"
	proof["fallback_regions"] = reg.get("preview_region") == ["find", "dagger-preview", "dagger"] and reg.get("cell_region") == ["find", "dagger-cell", ["find", "power-cell"]]
	proof["tread_matrix"] = reg.get("tread_regions") == [["dagger-treads0-0", "dagger-treads0-1", "dagger-treads0-2"], ["dagger-treads1-0", "dagger-treads1-1", "dagger-treads1-2"]]
	var d1 := _desc()
	d1["square_shape"] = true
	var r1 := state.source_unit_type_load_state(d1, "dagger")
	proof["soft_shadow_square"] = r1.get("regions").get("soft_shadow_region") == "square-shadow" and r1.get("settings_checked") == false
	proof["soft_shadow_linear"] = reg.get("soft_shadow_region") == "particle" and r0.get("linear_checked") == true
	var d2 := _desc()
	d2["settings_present"] = false
	var r2 := state.source_unit_type_load_state(d2, "dagger")
	proof["soft_shadow_circle"] = r2.get("regions").get("soft_shadow_region") == "circle-shadow" and r2.get("linear_checked") == false
	proof["wreck_segment_clip"] = reg.get("wreck_regions") == ["dagger-wreck0", "dagger-wreck1", "dagger-wreck2"] and reg.get("segment_regions") == ["dagger-segment0", "dagger-segment1"] and r0.get("clip_size") == 60.0 and reg.get("shadow_region") == "full"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_UNIT_TYPE_LOAD_PROOF " + JSON.stringify(proof))
	get_tree().quit()
