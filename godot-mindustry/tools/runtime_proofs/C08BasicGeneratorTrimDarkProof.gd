extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- BasicGenerator.trimDark() (N2717): core/src/mindustry/maps/generators/BasicGenerator.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var block: Array = []
	var wall: Array = []
	for i in range(9):
		block.append("air")
		wall.append("wall")
	var result: Dictionary = state.source_basic_generator_trim_dark_state(3, 3, block, wall, {"1,1": 0.5})
	proof["trim_center_and_cross"] = result["block"][4] == "wall" and result["block"][1] == "wall" and result["block"][3] == "wall" and result["block"][5] == "wall" and result["block"][7] == "wall"
	proof["trim_corners_kept"] = result["block"][0] == "air" and result["block"][8] == "air"
	var oob: Dictionary = state.source_basic_generator_trim_dark_state(3, 3, block, wall, {"-1,1": 2.0})
	proof["trim_oob_darkness_counts"] = oob["block"][3] == "wall" and oob["block"][0] == "air"
	var zero: Dictionary = state.source_basic_generator_trim_dark_state(3, 3, block, wall, {"1,1": 0.0})
	proof["trim_zero_not_dark"] = zero["block"] == block
	var negative: Dictionary = state.source_basic_generator_trim_dark_state(3, 3, block, wall, {"1,1": -1.0})
	proof["trim_negative_not_dark"] = negative["block"] == block
	var all_dark: Dictionary = state.source_basic_generator_trim_dark_state(3, 3, block, wall, {"0,0": 1.0, "2,0": 1.0, "0,2": 1.0, "2,2": 1.0, "1,1": 1.0})
	proof["trim_all_dark_all_wall"] = all_dark["block"] == wall
	proof["trim_input_unmutated"] = block[4] == "air"
	proof["trim_one_key"] = result.size() == 1 and result.has("block")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorTrimDarkProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
