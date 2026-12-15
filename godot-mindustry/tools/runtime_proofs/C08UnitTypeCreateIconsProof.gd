extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var packer: Dictionary = {"id": "packer"}
	var sample: Dictionary = {"id": "sample"}
	var base: Dictionary = {"name": "mono", "constructor_present": true, "outlines": false, "always_create_outline": false, "outline_color": "dark", "outline_radius": 3, "leg_base_exists": false, "segments": 0, "segment_region_names": [], "mod_name": null, "sample_is_crawlc": false, "sample_is_tankc": false, "tread_rects": [], "tread_frames": 0, "tread_pull_offset": 0, "tread_width": 0, "tread_height": 0}
	var no_ctor: Dictionary = base.duplicate()
	no_ctor["constructor_present"] = false
	var rt: Dictionary = state.source_unit_type_create_icons_state(no_ctor, packer, sample, [], [], null, [], [])
	proof["unit_type_create_icons_no_constructor"] = rt.get("throws") == true and rt.get("message") == "No constructor set up for unit 'mono', add this argument to your units field: `constructor = UnitEntity::create`" and rt.get("sample") == null
	var ra: Dictionary = state.source_unit_type_create_icons_state(base, packer, sample, [{"is_atlas": true, "name": "mono-cell", "outline_exists": false}, {"is_atlas": false, "name": "plain", "outline_exists": false}], [], null, [], [])
	proof["unit_type_create_icons_atlas_outline"] = ra.get("ops").has({"op": "packer_add", "page": "main", "name": "mono-cell-outline"}) and ra.get("throws") == false and is_same(ra.get("sample"), sample)
	var rs: Dictionary = state.source_unit_type_create_icons_state(base, packer, sample, [{"is_atlas": true, "name": "mono-cell", "outline_exists": true}], [], null, [], [])
	proof["unit_type_create_icons_skip_existing"] = not rs.get("ops").has({"op": "packer_add", "page": "main", "name": "mono-cell-outline"})
	var with_outlines: Dictionary = base.duplicate()
	with_outlines["outlines"] = true
	with_outlines["always_create_outline"] = true
	with_outlines["leg_base_exists"] = true
	var targets: Array = [{"name": "mono", "found": true, "is_region": true}, {"name": "mono-joint", "found": false, "is_region": false}]
	var ro: Dictionary = state.source_unit_type_create_icons_state(with_outlines, packer, sample, [], targets, {"name": "mono-leg-base", "found": true, "is_region": false}, [], [])
	proof["unit_type_create_icons_outline_seq"] = ro.get("ops").has({"op": "make_outline", "page": "main", "target": "mono", "always": true, "outline_color": "dark", "outline_radius": 3}) and ro.get("ops").has({"op": "make_outline", "page": "main", "target": "mono-leg-base", "always": false, "outline_color": "dark", "outline_radius": 3})
	var crawler: Dictionary = with_outlines.duplicate()
	crawler["sample_is_crawlc"] = true
	crawler["segments"] = 2
	crawler["segment_region_names"] = ["mono-segment0", "mono-segment1"]
	crawler["leg_base_exists"] = false
	var rc: Dictionary = state.source_unit_type_create_icons_state(crawler, packer, sample, [], [], null, [], [])
	proof["unit_type_create_icons_crawler_segments"] = rc.get("ops").has({"op": "make_outline_segment", "region": "mono-segment0", "name": "mono-segment-outline0", "outline_color": "dark", "outline_radius": 3}) and rc.get("ops").has({"op": "make_outline_segment", "region": "mono-segment1", "name": "mono-segment-outline1", "outline_color": "dark", "outline_radius": 3})
	var weapons: Array = [{"name": "", "top": true, "outlined": false, "parts_under": false, "region_name": "w0"}, {"name": "mono-gun", "top": false, "outlined": true, "parts_under": false, "region_name": "w1"}, {"name": "mono-gun2", "top": true, "outlined": true, "parts_under": false, "region_name": "w2"}]
	var rw: Dictionary = state.source_unit_type_create_icons_state(with_outlines, packer, sample, [], [], {"name": "mono-leg-base", "found": true, "is_region": false}, weapons, [])
	proof["unit_type_create_icons_weapon_filter"] = rw.get("ops").has({"op": "make_outline", "page": "main", "target": "w2", "always": false, "outline_color": "dark", "outline_radius": 3}) and not rw.get("ops").has({"op": "make_outline", "page": "main", "target": "w1", "always": true, "outline_color": "dark", "outline_radius": 3})
	var tank: Dictionary = base.duplicate()
	tank["sample_is_tankc"] = true
	tank["tread_rects"] = [{"x": -1.0, "y": -2.0, "width": 1.0, "height": 4.0}]
	tank["tread_frames"] = 2
	tank["tread_pull_offset"] = 1
	tank["tread_width"] = 2
	tank["tread_height"] = 4
	var pixels: Array = [[10, 11], [20, 21], [30, 31], [40, 41]]
	var rk: Dictionary = state.source_unit_type_create_icons_state(tank, packer, sample, [], [], null, [], pixels)
	proof["unit_type_create_icons_tread_frames"] = rk.get("tread_frames") == [[10, 20, 30, 40], [20, 30, 40, 20]]
	proof["unit_type_create_icons_no_outlines"] = ra.get("ops") == [{"op": "super_create_icons", "packer": packer}, {"op": "constructor_get"}, {"op": "get_regions_to_outline"}, {"op": "packer_get", "name": "mono-cell"}, {"op": "pixmaps_outline", "name": "mono-cell", "outline_color": "dark", "outline_radius": 3}, {"op": "check_bleed", "name": "mono-cell"}, {"op": "packer_add", "page": "main", "name": "mono-cell-outline"}, {"op": "dispose", "name": "mono-cell"}]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitTypeCreateIconsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
