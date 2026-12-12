extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- BasicGenerator.median(int) (N2725): core/src/mindustry/maps/generators/BasicGenerator.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var floor_id: Array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
	var block_id: Array = [9, 8, 7, 6, 5, 4, 3, 2, 1]
	var r1: Dictionary = state.source_basic_generator_median_state(3, 3, floor_id, block_id, 1)
	proof["median_radius1_identity_strict"] = r1["floor_id"] == floor_id and r1["block_id"] == block_id and r1["throws"] == false
	var r2: Dictionary = state.source_basic_generator_median_state(3, 3, floor_id, block_id, 2)
	proof["median_radius2_grid"] = r2["floor_id"] == [4, 4, 5, 5, 5, 6, 7, 7, 8] and r2["block_id"] == [8, 7, 7, 6, 5, 5, 5, 4, 4]
	var pct: Dictionary = state.source_basic_generator_median_percentile_state(3, 3, floor_id, block_id, 2, 0.5)
	proof["median_delegate_equals_percentile"] = pct["floor_id"] == r2["floor_id"] and pct["block_id"] == r2["block_id"]
	var r0: Dictionary = state.source_basic_generator_median_state(3, 3, floor_id, block_id, 0)
	proof["median_radius0_throws"] = r0["throws"] == true and r0["floor_id"] == floor_id and r0["block_id"] == block_id
	var rneg: Dictionary = state.source_basic_generator_median_state(3, 3, floor_id, block_id, -2)
	proof["median_negative_radius_throws"] = rneg["throws"] == true and rneg["floor_id"] == floor_id
	proof["median_input_unmutated"] = floor_id == [1, 2, 3, 4, 5, 6, 7, 8, 9] and block_id == [9, 8, 7, 6, 5, 4, 3, 2, 1]
	var single: Dictionary = state.source_basic_generator_median_state(1, 1, [7], [8], 1)
	proof["median_single_tile"] = single["floor_id"] == [7] and single["block_id"] == [8] and single["throws"] == false
	proof["median_three_keys"] = r2.size() == 3 and r2.has("throws")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorMedianProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
