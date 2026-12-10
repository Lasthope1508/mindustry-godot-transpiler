extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _grid(width: int, height: int) -> Dictionary:
	var grid: Dictionary = {}
	for gx in range(width):
		for gy in range(height):
			grid["%d,%d" % [gx, gy]] = {"block": "b%d_%d" % [gx, gy], "floor": "f%d_%d" % [gx, gy], "overlay": "o%d_%d" % [gx, gy], "packed_data": gx * 100 + gy, "block_synthetic": false}
	return grid


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MirrorFilter.apply(GenerateInput) (N2670):
	# maps/filters/MirrorFilter.java:33-52. 7x7 grid, angle 45: the
	# mirror line is x + y == 6 through the center (3,3); mirror
	# points computed offline in float64, same formulas as GD.
	var grid: Dictionary = _grid(7, 7)

	# (1,1) is left of the line (1 + 1 < 6): nothing changes.
	var left_side: Dictionary = state.source_mirror_filter_apply_state("in-block", "in-floor", "in-overlay", 999, 1, 1, 7, 7, 45, false, grid)
	proof["mirror_filter_apply_left_side_unchanged"] = left_side == {"block": "in-block", "floor": "in-floor", "overlay": "in-overlay", "packed_data": 999}
	# (5,5) mirrors across x + y == 6 to (1,1): that tile is copied.
	var mirrored: Dictionary = state.source_mirror_filter_apply_state("in-block", "in-floor", "in-overlay", 999, 5, 5, 7, 7, 45, false, grid)
	proof["mirror_filter_apply_right_side_mirrored"] = mirrored == {"block": "b1_1", "floor": "f1_1", "overlay": "o1_1", "packed_data": 101}
	# the mirrored tile (1,1) has a synthetic block: the block is
	# kept but floor/overlay/packed data are still copied.
	var synth_grid: Dictionary = _grid(7, 7)
	synth_grid["1,1"] = {"block": "b1_1", "floor": "f1_1", "overlay": "o1_1", "packed_data": 101, "block_synthetic": true}
	var synthetic: Dictionary = state.source_mirror_filter_apply_state("in-block", "in-floor", "in-overlay", 999, 5, 5, 7, 7, 45, false, synth_grid)
	proof["mirror_filter_apply_synthetic_block_kept"] = synthetic == {"block": "in-block", "floor": "f1_1", "overlay": "o1_1", "packed_data": 101}
	# rotate mirrors the point itself: (6,2) -> (0,4).
	var rotated: Dictionary = state.source_mirror_filter_apply_state("in-block", "in-floor", "in-overlay", 999, 6, 2, 7, 7, 45, true, grid)
	proof["mirror_filter_apply_rotate_mirrors_point"] = rotated == {"block": "b0_4", "floor": "f0_4", "overlay": "o0_4", "packed_data": 4}
	# non-square map (6x7) at 45 degrees takes the special case:
	# (5,5) -> (0,1).
	var narrow_grid: Dictionary = _grid(6, 7)
	var nonsquare: Dictionary = state.source_mirror_filter_apply_state("in-block", "in-floor", "in-overlay", 999, 5, 5, 6, 7, 45, false, narrow_grid)
	proof["mirror_filter_apply_nonsquare_special_case"] = nonsquare == {"block": "b0_1", "floor": "f0_1", "overlay": "o0_1", "packed_data": 1}
	# angle 30 mirrors (6,6) to (-1.098, 1.902): the lookup clamps
	# to (0,1) (GenerateInput.tile clamps, N2645 precedent).
	var clamped: Dictionary = state.source_mirror_filter_apply_state("in-block", "in-floor", "in-overlay", 999, 6, 6, 7, 7, 30, false, grid)
	proof["mirror_filter_apply_mirrored_point_clamped"] = clamped == {"block": "b0_1", "floor": "f0_1", "overlay": "o0_1", "packed_data": 1}
	# clipHalfLine helper: (3,4) in the (-10,-10,10,10) rect scales
	# by 1/0.4 = 2.5 to (7.5, 10.0). Epsilon is 1e-6, not 1e-9:
	# the helper returns a Vector2, whose components are float32.
	var clipped: Vector2 = state._mirror_filter_clip_half_line(3.0, 4.0, -10.0, -10.0, 10.0, 10.0)
	proof["mirror_filter_clip_half_line_positive"] = absf(clipped.x - 7.5) < 0.000001 and absf(clipped.y - 10.0) < 0.000001
	# clipHalfLine helper: (-6,2) scales by 1/0.6 to (-10, 10/3).
	var clipped_neg: Vector2 = state._mirror_filter_clip_half_line(-6.0, 2.0, -10.0, -10.0, 10.0, 10.0)
	proof["mirror_filter_clip_half_line_negative"] = absf(clipped_neg.x - -10.0) < 0.000001 and absf(clipped_neg.y - 3.3333333333333335) < 0.000001

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MirrorFilterApplyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
