extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var border := {"border_darkness": true, "tiles_width": 10, "tiles_height": 10}
	var edge0 := state.source_world_get_darkness_state(0, 5, border)
	var edge2 := state.source_world_get_darkness_state(2, 5, border)
	var edge3 := state.source_world_get_darkness_state(3, 5, border)
	var outside := state.source_world_get_darkness_state(-1, 5, border)
	proof["border_edge_blend"] = edge0.get("darkness") == 4.0 and edge0.get("edge_dst") == 0 and edge2.get("darkness") == 0.0 and edge3.get("darkness") == 0.0 and outside.get("darkness") == 6.0 and outside.get("edge_dst") == -1
	var limited := {"border_darkness": true, "limit_map_area": true, "limit_x": 2, "limit_y": 2, "limit_width": 6, "limit_height": 6, "tiles_width": 10, "tiles_height": 10}
	var lim_edge := state.source_world_get_darkness_state(2, 5, limited)
	var lim_in := state.source_world_get_darkness_state(5, 5, limited)
	proof["limit_area_edge"] = lim_edge.get("edge_dst") == 0 and lim_edge.get("darkness") == 4.0 and lim_in.get("edge_dst") == 2 and lim_in.get("darkness") == 0.0
	var sector_ctx := {"has_sector": true, "preset_present": false, "rect_rotation": 0.0, "angle_to_center": 0.0, "corners": 6, "sector_size": 20.0, "distance_line_point": 27.712812921102035, "noise_1": 0.0, "noise_2": 0.0}
	var circle := state.source_world_get_darkness_state(5, 5, sector_ctx)
	proof["sector_circle"] = circle.get("sector_evaluated") == true and circle.get("circle_dst") == 10 and circle.get("darkness") == 10.0
	var noisy_ctx := sector_ctx.duplicate()
	noisy_ctx["distance_line_point"] = 0.0
	noisy_ctx["noise_1"] = 6.9
	noisy_ctx["noise_2"] = 0.0
	var noisy := state.source_world_get_darkness_state(5, 5, noisy_ctx)
	var neg_ctx := sector_ctx.duplicate()
	neg_ctx["distance_line_point"] = 0.0
	neg_ctx["noise_1"] = 4.5
	var neg := state.source_world_get_darkness_state(5, 5, neg_ctx)
	proof["noise_and_truncate"] = noisy.get("circle_dst") == 0 and noisy.get("darkness") == 0.0 and neg.get("circle_dst") == -1 and neg.get("darkness") == 0.0
	var tile_ctx := {"tile_present": true, "tile_darkened": true, "tile_data": 5}
	var tile_dark := state.source_world_get_darkness_state(5, 5, tile_ctx)
	var tile_light := state.source_world_get_darkness_state(5, 5, {"tile_present": true, "tile_darkened": false, "tile_data": 5})
	var tile_none := state.source_world_get_darkness_state(5, 5, {"tile_present": false, "tile_darkened": true, "tile_data": 5})
	proof["tile_darkened_max"] = tile_dark.get("darkness") == 5.0 and tile_light.get("darkness") == 0.0 and tile_none.get("darkness") == 0.0
	var none := state.source_world_get_darkness_state(5, 5, {})
	proof["no_darkness_zero"] = none.get("darkness") == 0.0 and none.get("edge_dst") == null and none.get("circle_dst") == null
	proof["short_circuit_flags"] = none.get("border_evaluated") == false and none.get("sector_evaluated") == false and none.get("tile_evaluated") == false and edge0.get("border_evaluated") == true
	var preset_ctx := sector_ctx.duplicate()
	preset_ctx["preset_present"] = true
	var preset := state.source_world_get_darkness_state(5, 5, preset_ctx)
	var no_sector := state.source_world_get_darkness_state(5, 5, {"has_sector": false, "preset_present": false})
	proof["preset_sector_skips_circle"] = preset.get("sector_evaluated") == false and preset.get("darkness") == 0.0 and no_sector.get("sector_evaluated") == false
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldGetDarknessProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
