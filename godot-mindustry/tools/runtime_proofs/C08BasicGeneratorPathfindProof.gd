extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}


	var th: Dictionary = {"name": "tile-heuristic"}
	var dh: Dictionary = {"name": "distance-heuristic"}
	var tiles: Array = [
		{"x": 0, "y": 0, "darkness": 0.0},
		{"x": 1, "y": 0, "darkness": 1.0},
		{"x": 2, "y": 0, "darkness": 1.5},
	]
	var astar_result: Array = [[0, 0], [1, 0]]
	var result: Dictionary = state.source_basic_generator_pathfind_state(0, 0, 5, 6, th, dh, tiles, astar_result)
	proof["basic_generator_pathfind_astar_op"] = result.get("ops").size() == 1 and result.get("ops")[0][0] == "astar_pathfind" and result.get("ops")[0][7] == "darkness<=1"
	proof["basic_generator_pathfind_coords_order"] = result.get("ops")[0][1] == 0 and result.get("ops")[0][2] == 0 and result.get("ops")[0][3] == 5 and result.get("ops")[0][4] == 6
	proof["basic_generator_pathfind_heuristics_identity"] = is_same(result.get("ops")[0][5], th) and is_same(result.get("ops")[0][6], dh)
	proof["basic_generator_pathfind_darkness_le_one"] = result.get("passable")[0] == true
	proof["basic_generator_pathfind_darkness_boundary"] = result.get("passable")[1] == true
	proof["basic_generator_pathfind_darkness_over"] = result.get("passable")[2] == false
	proof["basic_generator_pathfind_result_identity"] = is_same(result.get("path"), astar_result)
	proof["basic_generator_pathfind_input_not_mutated"] = tiles.size() == 3 and tiles[2].get("darkness") == 1.5

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorPathfindProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
