extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- BasicGenerator.cells(int) (N2717): core/src/mindustry/maps/generators/BasicGenerator.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var block: Array = ["stone", "air", "air", "stone"]
	var is_air: Array = [false, true, true, false]
	var wall: Array = ["wall", "wall", "wall", "wall"]
	var zero: Dictionary = state.source_basic_generator_cells_state(2, 2, block, is_air, wall, "air", 0)
	proof["cells_zero_iterations_rewrite"] = zero["block"] == ["wall", "air", "air", "wall"]
	var air9: Array = []
	var air_flag: Array = []
	var wall9: Array = []
	for i in range(9):
		air9.append("air")
		air_flag.append(true)
		wall9.append("wall")
	var born: Dictionary = state.source_basic_generator_cells_state(3, 3, air9, air_flag, wall9, "air", 1)
	proof["cells_birth_strict_equal_no_birth"] = born["block"][4] == "air" and born["block"][0] == "air"
	var born_small: Dictionary = state.source_basic_generator_cells_state(2, 2, ["air", "air", "air", "air"], [true, true, true, true], wall, "air", 1)
	proof["cells_oob_counts_alive_birth"] = born_small["block"] == ["wall", "wall", "wall", "wall"]
	var stone9: Array = []
	var stone_flag: Array = []
	for i in range(9):
		stone9.append("stone")
		stone_flag.append(false)
	var stays: Dictionary = state.source_basic_generator_cells_state(3, 3, stone9, stone_flag, wall9, "air", 1)
	proof["cells_all_wall_stays"] = stays["block"] == wall9
	var negative: Dictionary = state.source_basic_generator_cells_state(2, 2, block, is_air, wall, "air", -3)
	proof["cells_negative_iterations"] = negative["block"] == ["wall", "air", "air", "wall"]
	var full: Dictionary = state.source_basic_generator_cells_full_state(3, 3, air9, air_flag, wall9, "air", 1, 16, 16, 3)
	proof["cells_delegate_equals_full"] = full["block"] == born["block"]
	proof["cells_input_unmutated"] = block == ["stone", "air", "air", "stone"]
	proof["cells_one_key"] = zero.size() == 1 and zero.has("block")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorCellsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
