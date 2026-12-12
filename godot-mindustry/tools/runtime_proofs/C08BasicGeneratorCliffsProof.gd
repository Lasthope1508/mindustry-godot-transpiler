extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- BasicGenerator.cliffs() (N2717): core/src/mindustry/maps/generators/BasicGenerator.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var block: Array = ["air", "air", "air", "air", "stone", "air", "air", "air", "air"]
	var is_static: Array = [false, false, false, false, true, false, false, false, false]
	var data: Array = [7, 0, 0, 0, 0, 0, 0, 0, 0]
	var result: Dictionary = state.source_basic_generator_cliffs_state(3, 3, block, is_static, data, "cliff", "air")
	proof["cliffs_full_rotation_byte_wrap"] = result["block"][4] == "cliff" and result["data"][4] == -1
	proof["cliffs_skipped_data_passthrough"] = result["data"][0] == 7 and result["block"][0] == "air"
	var all_static_block: Array = []
	var all_static_flag: Array = []
	var zero_data: Array = []
	for i in range(9):
		all_static_block.append("stone")
		all_static_flag.append(true)
		zero_data.append(9)
	var all_static: Dictionary = state.source_basic_generator_cliffs_state(3, 3, all_static_block, all_static_flag, zero_data, "cliff", "air")
	proof["cliffs_all_static_becomes_air"] = all_static["block"] == ["air", "air", "air", "air", "air", "air", "air", "air", "air"] and all_static["data"] == [0, 0, 0, 0, 0, 0, 0, 0, 0]
	var edge: Dictionary = state.source_basic_generator_cliffs_state(2, 1, ["stone", "air"], [true, false], [0, 0], "cliff", "air")
	proof["cliffs_edge_bitmask"] = edge["block"] == ["cliff", "air"] and edge["data"] == [1, 0]
	var existing: Dictionary = state.source_basic_generator_cliffs_state(3, 3, ["air", "air", "air", "air", "cliff", "air", "air", "air", "air"], is_static, [0, 0, 0, 0, 42, 0, 0, 0, 0], "cliff", "air")
	proof["cliffs_existing_cliff_kept"] = existing["block"][4] == "cliff" and existing["data"][4] == 42
	var partial_block: Array = ["stone", "stone", "stone", "stone", "stone", "air", "stone", "air", "stone"]
	var partial_static: Array = [true, true, true, true, true, false, true, false, true]
	var partial: Dictionary = state.source_basic_generator_cliffs_state(3, 3, partial_block, partial_static, zero_data, "cliff", "air")
	proof["cliffs_partial_bitmask"] = partial["block"][4] == "cliff" and partial["data"][4] == 5 and partial["block"][0] == "air"
	proof["cliffs_input_unmutated"] = block[4] == "stone" and data[4] == 0
	proof["cliffs_two_keys"] = result.size() == 2 and result.has("block") and result.has("data")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorCliffsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
