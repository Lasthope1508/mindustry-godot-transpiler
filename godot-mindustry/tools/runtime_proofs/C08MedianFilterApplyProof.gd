extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _grid_7x7() -> Dictionary:
	var grid: Dictionary = {}
	for gx in range(7):
		for gy in range(7):
			grid["%d,%d" % [gx, gy]] = {"block_id": (gx * 7 + gy) % 13, "floor_id": (gx * 11 + gy * 3) % 19}
	return grid


func _names() -> Dictionary:
	var names: Dictionary = {}
	for i in range(19):
		names[i] = "block%d" % i
	return names


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MedianFilter.apply(GenerateInput) (N2670):
	# maps/filters/MedianFilter.java:36-57. 7x7 grid, center (3,3),
	# radius 2: the 13 circle tiles sort to block ids
	# [0, 3, 4, 4, 5, 5, 6, 9, 10, 10, 11, 12, 12] and floor ids
	# [1, 1, 4, 7, 7, 9, 10, 12, 12, 15, 15, 17, 18] (computed
	# offline in float64, same formulas as the GD function).
	var grid: Dictionary = _grid_7x7()
	var names: Dictionary = _names()
	var empty_synthetic: Dictionary = {}

	# percentile 0.5 picks the middle of both sorted lists.
	var middle: Dictionary = state.source_median_filter_apply_state("stone", false, "ore-copper", 2.0, 0.5, 3, 3, 7, 7, grid, names, empty_synthetic)
	proof["median_filter_apply_median_picks_middle"] = middle == {"block": "block6", "floor": "block10", "overlay": "ore-copper"}
	# percentile 0.0 picks the minimum of both sorted lists.
	var minimum: Dictionary = state.source_median_filter_apply_state("stone", false, "ore-copper", 2.0, 0.0, 3, 3, 7, 7, grid, names, empty_synthetic)
	proof["median_filter_apply_percentile_zero_picks_min"] = minimum == {"block": "block0", "floor": "block1", "overlay": "ore-copper"}
	# percentile 1.0 picks the maximum of both sorted lists.
	var maximum: Dictionary = state.source_median_filter_apply_state("stone", false, "ore-copper", 2.0, 1.0, 3, 3, 7, 7, grid, names, empty_synthetic)
	proof["median_filter_apply_percentile_one_picks_max"] = maximum == {"block": "block12", "floor": "block18", "overlay": "ore-copper"}
	# the chosen block (id 6) is synthetic: the floor still updates
	# but the block is kept.
	var synthetic_choice: Dictionary = state.source_median_filter_apply_state("stone", false, "ore-copper", 2.0, 0.5, 3, 3, 7, 7, grid, names, {6: true})
	proof["median_filter_apply_synthetic_choice_keeps_block"] = synthetic_choice == {"block": "stone", "floor": "block10", "overlay": "ore-copper"}
	# the input block is synthetic: the chosen block is not applied.
	var synthetic_input: Dictionary = state.source_median_filter_apply_state("stone", true, "ore-copper", 2.0, 0.5, 3, 3, 7, 7, grid, names, empty_synthetic)
	proof["median_filter_apply_synthetic_input_keeps_block"] = synthetic_input == {"block": "stone", "floor": "block10", "overlay": "ore-copper"}
	# radius truncates: (6,3) carries block id 99 at distance 3 --
	# radius 2.9 scans rad 2, so at percentile 1.0 the block is the
	# rad-2 maximum 12, not 99 (Java (int)2.9 == 2, not 3).
	var trunc_grid: Dictionary = _grid_7x7()
	trunc_grid["6,3"] = {"block_id": 99, "floor_id": 18}
	var truncated: Dictionary = state.source_median_filter_apply_state("stone", false, "ore-copper", 2.9, 1.0, 3, 3, 7, 7, trunc_grid, names, empty_synthetic)
	proof["median_filter_apply_radius_truncates"] = truncated.get("block") == "block12"
	# the overlay is untouched by MedianFilter and carried through.
	proof["median_filter_apply_overlay_carried_through"] = middle.get("overlay") == "ore-copper"
	# deterministic: the same call twice gives the same triple.
	var again: Dictionary = state.source_median_filter_apply_state("stone", false, "ore-copper", 2.0, 0.5, 3, 3, 7, 7, grid, names, empty_synthetic)
	proof["median_filter_apply_deterministic"] = again == middle

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MedianFilterApplyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
