extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- BasicGenerator.inverseFloodFill(Tile) (N2717): core/src/mindustry/maps/generators/BasicGenerator.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var block: Array = []
	var wall: Array = []
	for y in range(5):
		for x in range(5):
			block.append("stone" if x == 2 else "air")
			wall.append("wall")
	var result: Dictionary = state.source_basic_generator_inverse_flood_fill_state(5, 5, block, wall, "air", 0, 0)
	proof["flood_reached_side_kept"] = result["block"][0] == "air" and result["block"][21] == "air"
	proof["flood_unreached_side_walled"] = result["block"][4] == "wall" and result["block"][24] == "wall"
	proof["flood_wall_column_kept"] = result["block"][2] == "stone" and result["block"][22] == "stone"
	var on_wall: Dictionary = state.source_basic_generator_inverse_flood_fill_state(5, 5, block, wall, "air", 2, 2)
	proof["flood_start_on_wall"] = on_wall["block"][4] == "air" and on_wall["block"][0] == "air" and on_wall["block"][12] == "stone"
	var pocket: Array = ["air", "air", "air", "air", "air", "air", "stone", "stone", "stone", "air", "air", "stone", "air", "stone", "air", "air", "stone", "stone", "stone", "air", "air", "air", "air", "air", "air"]
	var pocket_wall: Array = []
	for i in range(25):
		pocket_wall.append("wall")
	var pocket_result: Dictionary = state.source_basic_generator_inverse_flood_fill_state(5, 5, pocket, pocket_wall, "air", 0, 0)
	proof["flood_enclosed_pocket"] = pocket_result["block"][12] == "wall" and pocket_result["block"][0] == "air"
	var single: Dictionary = state.source_basic_generator_inverse_flood_fill_state(1, 1, ["air"], ["wall"], "air", 0, 0)
	proof["flood_single_air"] = single["block"] == ["air"]
	proof["flood_non_air_unused_kept"] = pocket_result["block"][6] == "stone"
	proof["flood_input_unmutated"] = block[4] == "air"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorInverseFloodFillProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
