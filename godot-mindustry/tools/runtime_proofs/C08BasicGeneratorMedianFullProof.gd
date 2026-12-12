extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- BasicGenerator.median(int, double, Block) (N2725): core/src/mindustry/maps/generators/BasicGenerator.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var floor_id: Array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
	var block_id: Array = [9, 8, 7, 6, 5, 4, 3, 2, 1]
	var plain: Dictionary = state.source_basic_generator_median_full_state(3, 3, floor_id, block_id, 2, 0.5, false, 0)
	proof["full_no_target_grid"] = plain["floor_id"] == [4, 4, 5, 5, 5, 6, 7, 7, 8] and plain["block_id"] == [8, 7, 7, 6, 5, 5, 5, 4, 4] and plain["throws"] == false
	var tfloor: Array = [1, 2, 3, 4, 9, 6, 7, 8, 10]
	var targeted: Dictionary = state.source_basic_generator_median_full_state(3, 3, tfloor, block_id, 2, 0.5, true, 9)
	proof["full_target_only_matching"] = targeted["floor_id"] == [1, 2, 3, 4, 6, 6, 7, 8, 10] and targeted["block_id"] == [9, 8, 7, 6, 5, 4, 3, 2, 1]
	var absent: Dictionary = state.source_basic_generator_median_full_state(3, 3, floor_id, block_id, 2, 0.5, true, 99)
	proof["full_target_absent_unchanged"] = absent["floor_id"] == floor_id and absent["block_id"] == block_id and absent["throws"] == false
	var absent0: Dictionary = state.source_basic_generator_median_full_state(3, 3, floor_id, block_id, 0, 0.5, true, 99)
	proof["full_target_absent_radius0_no_throw"] = absent0["throws"] == false and absent0["floor_id"] == floor_id
	var match0: Dictionary = state.source_basic_generator_median_full_state(3, 3, tfloor, block_id, 0, 0.5, true, 9)
	proof["full_target_match_radius0_throws"] = match0["throws"] == true and match0["floor_id"] == tfloor
	var one: Dictionary = state.source_basic_generator_median_full_state(3, 3, floor_id, block_id, 2, 1.0, false, 0)
	proof["full_percentile_one"] = one["floor_id"] == [5, 6, 6, 8, 9, 9, 8, 9, 9]
	proof["full_input_unmutated"] = floor_id == [1, 2, 3, 4, 5, 6, 7, 8, 9] and tfloor == [1, 2, 3, 4, 9, 6, 7, 8, 10]
	proof["full_three_keys"] = plain.size() == 3 and plain.has("throws")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorMedianFullProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
