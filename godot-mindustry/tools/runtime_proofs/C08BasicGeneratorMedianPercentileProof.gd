extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- BasicGenerator.median(int, double) (N2725): core/src/mindustry/maps/generators/BasicGenerator.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var floor_id: Array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
	var block_id: Array = [9, 8, 7, 6, 5, 4, 3, 2, 1]
	var half: Dictionary = state.source_basic_generator_median_percentile_state(3, 3, floor_id, block_id, 2, 0.5)
	proof["percentile_half_grid"] = half["floor_id"] == [4, 4, 5, 5, 5, 6, 7, 7, 8] and half["block_id"] == [8, 7, 7, 6, 5, 5, 5, 4, 4]
	var zero: Dictionary = state.source_basic_generator_median_percentile_state(3, 3, floor_id, block_id, 2, 0.0)
	proof["percentile_zero_min"] = zero["floor_id"] == [1, 1, 2, 1, 1, 2, 4, 4, 5] and zero["block_id"] == [5, 4, 4, 2, 1, 1, 2, 1, 1]
	var one: Dictionary = state.source_basic_generator_median_percentile_state(3, 3, floor_id, block_id, 2, 1.0)
	proof["percentile_one_clamps_max"] = one["floor_id"] == [5, 6, 6, 8, 9, 9, 8, 9, 9] and one["block_id"] == [9, 9, 8, 9, 9, 8, 6, 6, 5]
	var neg: Dictionary = state.source_basic_generator_median_percentile_state(3, 3, floor_id, block_id, 2, -0.5)
	proof["percentile_negative_clamps_min"] = neg["floor_id"] == zero["floor_id"] and neg["block_id"] == zero["block_id"]
	var nan_p: Dictionary = state.source_basic_generator_median_percentile_state(3, 3, floor_id, block_id, 2, NAN)
	proof["percentile_nan_index_zero"] = nan_p["floor_id"] == zero["floor_id"] and nan_p["throws"] == false
	var full: Dictionary = state.source_basic_generator_median_full_state(3, 3, floor_id, block_id, 2, 0.5, false, 0)
	proof["percentile_delegate_equals_full"] = full["floor_id"] == half["floor_id"] and full["block_id"] == half["block_id"]
	proof["percentile_input_unmutated"] = floor_id == [1, 2, 3, 4, 5, 6, 7, 8, 9] and block_id == [9, 8, 7, 6, 5, 4, 3, 2, 1]
	proof["percentile_three_keys"] = half.size() == 3 and half.has("throws")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorMedianPercentileProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
