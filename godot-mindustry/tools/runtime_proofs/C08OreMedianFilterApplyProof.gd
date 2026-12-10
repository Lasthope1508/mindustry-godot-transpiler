extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _grid_7x7() -> Dictionary:
	var grid: Dictionary = {}
	for gx in range(7):
		for gy in range(7):
			grid["%d,%d" % [gx, gy]] = {"overlay_id": (gx * 5 + gy * 2) % 9, "block_id": (gx + gy) % 4}
	return grid


func _names() -> Dictionary:
	var names: Dictionary = {}
	for i in range(9):
		names[i] = "block%d" % i
	return names


func _ready() -> void:
	var proof: Dictionary = {}

	# --- OreMedianFilter.apply(GenerateInput) (N2670):
	# maps/filters/OreMedianFilter.java:36-67. 7x7 grid, center
	# (3,3), radius 2, air id 0, spawn id 1, only block id 2 is
	# static. Overlay medians computed offline in float64, same
	# formulas as the GD function.
	var names: Dictionary = _names()
	var static_by_id: Dictionary = {2: true}

	# spawn overlay: the early return leaves the whole triple unchanged.
	var spawn_grid: Dictionary = _grid_7x7()
	var spawn_early: Dictionary = state.source_ore_median_filter_apply_state("stone", "grass", 1, 3, 3, 7, 7, 2.0, 0.5, 0, 1, spawn_grid, names, static_by_id)
	proof["ore_median_filter_apply_spawn_overlay_unchanged"] = spawn_early == {"block": "stone", "floor": "grass", "overlay": "block1"}
	# 2x2 all match (four tiles at (3,2),(2,2),(3,3),(2,3) carry
	# overlay 5, blocks non-static): percentile 0.5 median is 5.
	var match_grid: Dictionary = _grid_7x7()
	match_grid["3,2"] = {"overlay_id": 5, "block_id": 1}
	match_grid["2,2"] = {"overlay_id": 5, "block_id": 0}
	match_grid["3,3"] = {"overlay_id": 5, "block_id": 1}
	match_grid["2,3"] = {"overlay_id": 5, "block_id": 1}
	var middle: Dictionary = state.source_ore_median_filter_apply_state("stone", "grass", 5, 3, 3, 7, 7, 2.0, 0.5, 0, 1, match_grid, names, static_by_id)
	proof["ore_median_filter_apply_median_picks_middle"] = middle == {"block": "stone", "floor": "grass", "overlay": "block5"}
	# percentile 0.0 picks the minimum scanned overlay id.
	var minimum: Dictionary = state.source_ore_median_filter_apply_state("stone", "grass", 5, 3, 3, 7, 7, 2.0, 0.0, 0, 1, match_grid, names, static_by_id)
	proof["ore_median_filter_apply_percentile_zero_picks_min"] = minimum == {"block": "stone", "floor": "grass", "overlay": "block0"}
	# spawn overlays are excluded from the scan: every circle tile
	# is spawn except (3,3) -> 8 and (4,3) -> 7, so the median of
	# the two survivors [7, 8] is 8 (including spawn would give 1).
	var spawn_grid2: Dictionary = _grid_7x7()
	for dx in range(-2, 3):
		for dy in range(-2, 3):
			if dx * dx + dy * dy > 4:
				continue
			spawn_grid2["%d,%d" % [clampi(3 + dx, 0, 6), clampi(3 + dy, 0, 6)]] = {"overlay_id": 1, "block_id": 0}
	spawn_grid2["3,3"] = {"overlay_id": 8, "block_id": 0}
	spawn_grid2["4,3"] = {"overlay_id": 7, "block_id": 0}
	var excluded: Dictionary = state.source_ore_median_filter_apply_state("stone", "grass", 5, 3, 3, 7, 7, 2.0, 0.5, 0, 1, spawn_grid2, names, static_by_id)
	proof["ore_median_filter_apply_spawn_excluded_from_scan"] = excluded == {"block": "stone", "floor": "grass", "overlay": "block8"}
	# 2x2 mismatch ((3,2) overlay 7, not 5) resets the overlay to
	# air -- but the median assignment afterwards overwrites it, so
	# the final overlay is still the median 5 (see DEFERRED).
	var mismatch_grid: Dictionary = _grid_7x7()
	mismatch_grid["3,2"] = {"overlay_id": 7, "block_id": 1}
	mismatch_grid["2,2"] = {"overlay_id": 5, "block_id": 0}
	mismatch_grid["3,3"] = {"overlay_id": 5, "block_id": 1}
	mismatch_grid["2,3"] = {"overlay_id": 5, "block_id": 1}
	var mismatch: Dictionary = state.source_ore_median_filter_apply_state("stone", "grass", 5, 3, 3, 7, 7, 2.0, 0.5, 0, 1, mismatch_grid, names, static_by_id)
	proof["ore_median_filter_apply_two_by_two_mismatch_final_is_median"] = mismatch == {"block": "stone", "floor": "grass", "overlay": "block5"}
	# radius truncates: the plain grid gives median 5 at radius 2.9
	# (rad 2) while radius 3.0 would give 4.
	var plain_grid: Dictionary = _grid_7x7()
	var truncated: Dictionary = state.source_ore_median_filter_apply_state("stone", "grass", 5, 3, 3, 7, 7, 2.9, 0.5, 0, 1, plain_grid, names, static_by_id)
	proof["ore_median_filter_apply_radius_truncates"] = truncated == {"block": "stone", "floor": "grass", "overlay": "block5"}
	# percentile 1.0 resolves the maximum scanned id through the name map.
	var maximum: Dictionary = state.source_ore_median_filter_apply_state("stone", "grass", 5, 3, 3, 7, 7, 2.0, 1.0, 0, 1, match_grid, names, static_by_id)
	proof["ore_median_filter_apply_overlay_name_resolved"] = maximum == {"block": "stone", "floor": "grass", "overlay": "block8"}
	# deterministic: the same call twice gives the same triple.
	var again: Dictionary = state.source_ore_median_filter_apply_state("stone", "grass", 5, 3, 3, 7, 7, 2.0, 0.5, 0, 1, match_grid, names, static_by_id)
	proof["ore_median_filter_apply_deterministic"] = again == middle

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08OreMedianFilterApplyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
