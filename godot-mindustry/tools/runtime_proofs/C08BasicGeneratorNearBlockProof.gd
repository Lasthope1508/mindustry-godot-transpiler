extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- BasicGenerator.near(int, int, int, Block) (N2689): core/src/mindustry/maps/generators/BasicGenerator.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var grid: Dictionary = {}
	for gx in range(5):
		for gy in range(5):
			grid[str(gx) + "," + str(gy)] = "air"
	var diag: Dictionary = grid.duplicate()
	diag["3,3"] = "stone"
	proof["near_block_diagonal_match"] = state.source_basic_generator_near_block_state(diag, 5, 5, 2, 2, 2, "stone").get("near_block") == true
	var axis: Dictionary = grid.duplicate()
	axis["4,2"] = "stone"
	proof["near_block_axis_at_radius"] = state.source_basic_generator_near_block_state(axis, 5, 5, 2, 2, 2, "stone").get("near_block") == false
	var center: Dictionary = grid.duplicate()
	center["2,2"] = "stone"
	proof["near_block_rad_zero"] = state.source_basic_generator_near_block_state(center, 5, 5, 2, 2, 0, "stone").get("near_block") == false
	proof["near_block_rad_one_center"] = state.source_basic_generator_near_block_state(center, 5, 5, 2, 2, 1, "stone").get("near_block") == true
	var near_axis: Dictionary = grid.duplicate()
	near_axis["3,2"] = "stone"
	proof["near_block_rad_one_axis"] = state.source_basic_generator_near_block_state(near_axis, 5, 5, 2, 2, 1, "stone").get("near_block") == false
	var oob: Dictionary = grid.duplicate()
	oob["2,2"] = "stone"
	proof["near_block_out_of_bounds"] = state.source_basic_generator_near_block_state(oob, 2, 2, 2, 2, 3, "stone").get("near_block") == false
	proof["near_block_negative_rad"] = state.source_basic_generator_near_block_state(center, 5, 5, 2, 2, -2, "stone").get("near_block") == false
	var result: Dictionary = state.source_basic_generator_near_block_state(diag, 5, 5, 2, 2, 2, "stone")
	proof["near_block_one_key"] = result.size() == 1 and result.has("near_block") and typeof(result.get("near_block")) == TYPE_BOOL

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorNearBlockProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
