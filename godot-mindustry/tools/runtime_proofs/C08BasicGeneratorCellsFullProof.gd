extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- BasicGenerator.cells(int, int, int, int) (N2717): core/src/mindustry/maps/generators/BasicGenerator.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var wall9: Array = []
	for i in range(9):
		wall9.append("wall")
	var pair: Dictionary = state.source_basic_generator_cells_full_state(2, 1, ["stone", "air"], [false, true], ["wall", "wall"], "air", 1, 0, 0, 1)
	proof["cells_full_cradius_one_no_offsets"] = pair["block"] == ["wall", "air"]
	var center_block: Array = ["air", "air", "air", "air", "stone", "air", "air", "air", "air"]
	var center_air: Array = [true, true, true, true, false, true, true, true, true]
	var dies: Dictionary = state.source_basic_generator_cells_full_state(3, 3, center_block, center_air, wall9, "air", 1, 0, 1, 2)
	proof["cells_full_death_below_limit"] = dies["block"][4] == "air"
	var survives: Dictionary = state.source_basic_generator_cells_full_state(3, 3, center_block, center_air, wall9, "air", 1, 0, 0, 2)
	proof["cells_full_death_equal_survives"] = survives["block"][4] == "wall"
	proof["cells_full_oob_alive_corner"] = dies["block"][0] == "wall"
	var no_birth: Dictionary = state.source_basic_generator_cells_full_state(3, 3, center_block, center_air, wall9, "air", 1, 6, 1, 2)
	proof["cells_full_birth_equal_no_birth"] = no_birth["block"][0] == "air"
	var neg: Dictionary = state.source_basic_generator_cells_full_state(2, 1, ["stone", "air"], [false, true], ["wall", "wall"], "air", 1, 0, 1, -2)
	proof["cells_full_negative_cradius"] = neg["block"] == ["air", "air"]
	proof["cells_full_input_unmutated"] = center_block[4] == "stone"
	proof["cells_full_one_key"] = pair.size() == 1 and pair.has("block")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorCellsFullProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
