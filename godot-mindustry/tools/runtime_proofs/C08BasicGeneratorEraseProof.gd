extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- BasicGenerator.erase(int, int, int) (N2689): core/src/mindustry/maps/generators/BasicGenerator.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var grid: Dictionary = {}
	for gx in range(5):
		for gy in range(5):
			grid[str(gx) + "," + str(gy)] = "stone"
	var result: Dictionary = state.source_basic_generator_erase_state(grid, 5, 5, 2, 2, 2, "air")
	var out: Dictionary = result.get("tiles")
	proof["erase_center_and_diag"] = out.get("2,2") == "air" and out.get("3,3") == "air" and out.get("1,2") == "air"
	proof["erase_axis_at_radius_kept"] = out.get("4,2") == "stone" and out.get("2,0") == "stone"
	proof["erase_corner_kept"] = out.get("4,4") == "stone" and out.get("0,0") == "stone"
	proof["erase_input_unmutated"] = grid.get("2,2") == "stone"
	var rad0: Dictionary = state.source_basic_generator_erase_state(grid, 5, 5, 2, 2, 0, "air").get("tiles")
	proof["erase_rad_zero"] = rad0.get("2,2") == "stone"
	var negrad: Dictionary = state.source_basic_generator_erase_state(grid, 5, 5, 2, 2, -2, "air").get("tiles")
	proof["erase_negative_rad"] = negrad.get("2,2") == "stone" and negrad.size() == grid.size()
	var edge: Dictionary = state.source_basic_generator_erase_state(grid, 5, 5, 0, 0, 2, "air").get("tiles")
	proof["erase_clipped_no_new_keys"] = edge.size() == grid.size() and edge.get("0,0") == "air" and not edge.has("-1,0")
	proof["erase_one_key"] = result.size() == 1 and result.has("tiles")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorEraseProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
