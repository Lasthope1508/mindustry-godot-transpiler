extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- BasicGenerator.nearWall(int, int) (N2689): core/src/mindustry/maps/generators/BasicGenerator.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var grid: Dictionary = {}
	for gx in range(3):
		for gy in range(3):
			grid[str(gx) + "," + str(gy)] = "air"
	var diag: Dictionary = grid.duplicate()
	diag["2,2"] = "stone"
	proof["near_wall_diagonal_wall"] = state.source_basic_generator_near_wall_state(diag, 1, 1, "air").get("near_wall") == true
	proof["near_wall_all_air"] = state.source_basic_generator_near_wall_state(grid, 1, 1, "air").get("near_wall") == false
	var center: Dictionary = grid.duplicate()
	center["1,1"] = "stone"
	proof["near_wall_center_only"] = state.source_basic_generator_near_wall_state(center, 1, 1, "air").get("near_wall") == false
	proof["near_wall_missing_neighbours"] = state.source_basic_generator_near_wall_state({"0,0": "stone", "1,0": "air", "0,1": "air", "1,1": "air"}, 0, 0, "air").get("near_wall") == false
	proof["near_wall_cardinal_wall"] = state.source_basic_generator_near_wall_state({"0,0": "air", "1,0": "stone"}, 0, 0, "air").get("near_wall") == true
	proof["near_wall_empty_grid"] = state.source_basic_generator_near_wall_state({}, 5, 5, "air").get("near_wall") == false
	var result: Dictionary = state.source_basic_generator_near_wall_state(diag, 1, 1, "air")
	proof["near_wall_bool_type"] = typeof(result.get("near_wall")) == TYPE_BOOL
	proof["near_wall_one_key"] = result.size() == 1 and result.has("near_wall")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorNearWallProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
