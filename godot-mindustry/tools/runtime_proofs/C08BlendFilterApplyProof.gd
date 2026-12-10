extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _grid_7x7() -> Dictionary:
	var grid: Dictionary = {}
	for gx in range(7):
		for gy in range(7):
			grid["%d,%d" % [gx, gy]] = {"block": "stone", "floor": "grass", "overlay": "air"}
	return grid


func _ready() -> void:
	var proof: Dictionary = {}

	# --- BlendFilter.apply(GenerateInput) (N2670):
	# maps/filters/BlendFilter.java:34-60. 7x7 grid, center (3,3),
	# block "sand", floor "sand-water", ignore "air".
	var grid: Dictionary = _grid_7x7()

	# guard: the center floor already is the block, nothing changes.
	var guard_floor: Dictionary = state.source_blend_filter_apply_state("stone", "sand", "air", "sand", "sand-water", "air", true, 2.0, 3, 3, 7, 7, grid)
	proof["blend_filter_apply_guard_floor_is_block"] = guard_floor == {"block": "stone", "floor": "sand", "overlay": "air"}
	# guard: the configured block is air, nothing changes.
	var guard_air: Dictionary = state.source_blend_filter_apply_state("stone", "grass", "air", "air", "sand-water", "air", true, 2.0, 3, 3, 7, 7, grid)
	proof["blend_filter_apply_guard_block_is_air"] = guard_air == {"block": "stone", "floor": "grass", "overlay": "air"}
	# found: the neighbor (4,3) floor is sand, so the floor is replaced.
	var found_grid: Dictionary = _grid_7x7()
	found_grid["4,3"] = {"block": "stone", "floor": "sand", "overlay": "air"}
	var found_floor: Dictionary = state.source_blend_filter_apply_state("stone", "grass", "air", "sand", "sand-water", "air", true, 2.0, 3, 3, 7, 7, found_grid)
	proof["blend_filter_apply_found_replaces_floor"] = found_floor == {"block": "stone", "floor": "sand-water", "overlay": "air"}
	# found but the configured floor is not a floor: the block is replaced.
	var found_block: Dictionary = state.source_blend_filter_apply_state("stone", "grass", "air", "sand", "sand-water", "air", false, 2.0, 3, 3, 7, 7, found_grid)
	proof["blend_filter_apply_found_replaces_block"] = found_block == {"block": "sand-water", "floor": "grass", "overlay": "air"}
	# not found: no sand anywhere in the radius, nothing changes.
	var not_found: Dictionary = state.source_blend_filter_apply_state("stone", "grass", "air", "sand", "sand-water", "air", true, 2.0, 3, 3, 7, 7, grid)
	proof["blend_filter_apply_not_found_unchanged"] = not_found == {"block": "stone", "floor": "grass", "overlay": "air"}
	# guard: the center floor is the ignored block, nothing changes.
	var guard_ignore: Dictionary = state.source_blend_filter_apply_state("stone", "air", "air", "sand", "sand-water", "air", true, 2.0, 3, 3, 7, 7, grid)
	proof["blend_filter_apply_guard_floor_is_ignore"] = guard_ignore == {"block": "stone", "floor": "air", "overlay": "air"}
	# radius truncates: sand only at (6,3), distance 3 -- radius 2.9
	# scans rad 2, so it is not found (Java (int)2.9 == 2, not 3).
	var trunc_grid: Dictionary = _grid_7x7()
	trunc_grid["6,3"] = {"block": "stone", "floor": "sand", "overlay": "air"}
	var truncated: Dictionary = state.source_blend_filter_apply_state("stone", "grass", "air", "sand", "sand-water", "air", true, 2.9, 3, 3, 7, 7, trunc_grid)
	proof["blend_filter_apply_radius_truncates"] = truncated == {"block": "stone", "floor": "grass", "overlay": "air"}
	# deterministic: the same call twice gives the same triple.
	var again: Dictionary = state.source_blend_filter_apply_state("stone", "grass", "air", "sand", "sand-water", "air", true, 2.0, 3, 3, 7, 7, found_grid)
	proof["blend_filter_apply_deterministic"] = again == found_floor

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BlendFilterApplyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
