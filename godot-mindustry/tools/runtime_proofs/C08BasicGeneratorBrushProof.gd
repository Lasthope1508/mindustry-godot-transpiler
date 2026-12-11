extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- BasicGenerator.brush(Seq<Tile>, int) (N2689): core/src/mindustry/maps/generators/BasicGenerator.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var grid: Dictionary = {}
	for gx in range(7):
		for gy in range(5):
			grid[str(gx) + "," + str(gy)] = "stone"
	var result: Dictionary = state.source_basic_generator_brush_state(grid, 7, 5, [[1, 2], [5, 2]], 2, "air")
	var out: Dictionary = result.get("tiles")
	proof["brush_two_centers"] = out.get("1,2") == "air" and out.get("5,2") == "air" and out.get("2,3") == "air"
	proof["brush_axis_kept"] = out.get("3,2") == "stone" and out.get("1,4") == "stone"
	var empty: Dictionary = state.source_basic_generator_brush_state(grid, 7, 5, [], 2, "air").get("tiles")
	proof["brush_empty_path"] = empty.get("1,2") == "stone" and empty.size() == grid.size()
	var dup: Dictionary = state.source_basic_generator_brush_state(grid, 7, 5, [[1, 2], [1, 2]], 2, "air").get("tiles")
	proof["brush_duplicate_path"] = dup.get("1,2") == "air" and dup.get("3,2") == "stone"
	proof["brush_input_unmutated"] = grid.get("1,2") == "stone"
	var edge: Dictionary = state.source_basic_generator_brush_state(grid, 7, 5, [[0, 0]], 2, "air").get("tiles")
	proof["brush_edge_clip"] = edge.get("0,0") == "air" and edge.size() == grid.size() and not edge.has("-1,0")
	proof["brush_size_same"] = out.size() == grid.size()
	proof["brush_one_key"] = result.size() == 1 and result.has("tiles")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorBrushProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
