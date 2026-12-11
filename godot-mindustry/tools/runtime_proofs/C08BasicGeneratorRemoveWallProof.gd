extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- BasicGenerator.removeWall(int, int, int, Boolf<Block>) (N2689): core/src/mindustry/maps/generators/BasicGenerator.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var grid: Dictionary = {}
	for gx in range(5):
		for gy in range(5):
			grid[str(gx) + "," + str(gy)] = "stone"
	grid["3,3"] = "dirt"
	var result: Dictionary = state.source_basic_generator_remove_wall_state(grid, 5, 5, 2, 2, 2, ["stone"], "air")
	var out: Dictionary = result.get("tiles")
	proof["remove_wall_center_cleared"] = out.get("2,2") == "air" and out.get("3,2") == "air" and out.get("3,3") == "dirt"
	proof["remove_wall_axis_at_radius_kept"] = out.get("4,2") == "stone" and out.get("0,2") == "stone"
	proof["remove_wall_non_pred_kept"] = out.get("1,1") == "air" and out.get("3,3") == "dirt"
	proof["remove_wall_input_unmutated"] = grid.get("2,2") == "stone" and grid.get("3,3") == "dirt"
	var rad0: Dictionary = state.source_basic_generator_remove_wall_state(grid, 5, 5, 2, 2, 0, ["stone"], "air").get("tiles")
	proof["remove_wall_rad_zero"] = rad0.get("2,2") == "stone"
	var nopred: Dictionary = state.source_basic_generator_remove_wall_state(grid, 5, 5, 2, 2, 2, [], "air").get("tiles")
	proof["remove_wall_empty_pred"] = nopred.get("2,2") == "stone"
	proof["remove_wall_size_same"] = out.size() == grid.size()
	proof["remove_wall_one_key"] = result.size() == 1 and result.has("tiles")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorRemoveWallProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
