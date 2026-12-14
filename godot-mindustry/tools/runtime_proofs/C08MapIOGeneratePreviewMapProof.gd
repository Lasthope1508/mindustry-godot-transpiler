extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapIO.generatePreview(Map) (N2773, research C8-37 SLOT-C3):
	# MapIO.java:73-188. Pixmap-frame confirmed by main thread at
	# numbering 2026-12-14 (B4 N2761 precedent): stream/version/region
	# descriptor ops, CachedTile/WorldContext anonymous bodies not
	# ported -- per-tile callback results precomputed as events, GD
	# applies reset/branch/grid arithmetic verbatim, y-flip rows.

	# 2x2 map. Events in read order: create spawn overlay at (0,0),
	# create floor at (1,0), setBlock wall at (0,1), building core
	# size 1 at (1,1), tile-data floor branch at (1,0).
	var events: Array = [
		{"kind": "create", "x": 0, "y": 0, "overlay_id": 7, "floor_id": 3, "overlay_is_spawn": true, "overlay_color": 111, "floor_color": 900},
		{"kind": "create", "x": 1, "y": 0, "overlay_id": 0, "floor_id": 4, "overlay_is_spawn": false, "overlay_color": 901, "floor_color": 222},
		{"kind": "set_block", "x": 0, "y": 1, "color": 333},
		{"kind": "building", "x": 1, "y": 1, "team_color": 444, "size": 1, "is_core": true, "team_id": 5},
		{"kind": "building", "x": 1, "y": 1, "team_color": 444, "size": 1, "is_core": true, "team_id": 5},
		{"kind": "tile_data", "x": 1, "y": 0, "block_synthetic": false, "block_is_air": true, "block_minimap_color": 902, "has_overlay": false, "floor_minimap_color": 555},
	]
	var result: Dictionary = state.source_map_io_generate_preview_map_state(2, 2, 12, true, events)
	var pixels: Array = result.get("pixmap", {}).get("pixels", [])
	# y-flip: (0,0)->idx2 overlay 111; (1,0)->idx3 tile_data 555 over
	# create 222; (0,1)->idx0 wall 333 drawn over floors; (1,1)->idx1
	# building 444. Shade from setBlock lands floors (0, 2-1-1+1=1)
	# -> idx0, overwritten by wall draw 333.
	proof["preview_map_resets_spawns_teams"] = result.get("spawns") == 1 and result.get("teams", []) == [5]
	var unknown: Dictionary = state.source_map_io_generate_preview_map_state(2, 2, 99, false, events)
	proof["preview_map_unknown_version_throws"] = unknown.get("throws") == true and unknown.get("message") == "Unknown save version: 99. Are you trying to load a save from a newer version?" and unknown.get("spawns") == 0 and unknown.get("teams", [1]) == []
	var ops: Array = result.get("ops", [])
	proof["preview_map_region_ops_version12"] = ops == ["read_header", "read_region:meta", "skip_chunk", "read_region:content", "read_region:preview_map", "draw_walls", "dispose_walls", "set_temporary_mapper_null"]
	# create overlay 111 at idx2, then setBlock shade (127<<24) overwrites floors idx2 per Java +1 row.
	proof["preview_map_create_overlay_spawn"] = result.get("spawns") == 1 and pixels.size() == 4 and pixels[2] == 2130706432
	proof["preview_map_set_block_wall_shade"] = pixels.size() == 4 and pixels[0] == 333
	proof["preview_map_building_team_core"] = pixels.size() == 4 and pixels[1] == 444 and result.get("teams", []).size() == 1
	proof["preview_map_tile_data_branches"] = pixels.size() == 4 and pixels[3] == 555
	proof["preview_map_draw_dispose_finally"] = ops.size() == 8 and ops[5] == "draw_walls" and ops[7] == "set_temporary_mapper_null" and unknown.get("ops", []) == ["read_header", "set_temporary_mapper_null"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapIOGeneratePreviewMapProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
