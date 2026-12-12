extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.addDarkness(Tiles) (N2715): core/src/mindustry/core/World.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var all_dark: Array = [true, true, true, true, true, true, true, true, true]
	proof["add_darkness_all_darkened_3x3_full_five"] = state.source_world_add_darkness_state(3, 3, all_dark, [0, 0, 0, 0, 0, 0, 0, 0, 0]).get("data") == [5, 5, 5, 5, 5, 5, 5, 5, 5]
	var center_dark: Array = []
	var sevens: Array = []
	for i in range(25):
		center_dark.append(i == 12)
		sevens.append(7)
	var center_result: Array = state.source_world_add_darkness_state(5, 5, center_dark, sevens).get("data")
	proof["add_darkness_single_dark_center_erodes_zero"] = center_result[12] == 0 and center_result[0] == 7 and center_result[24] == 7
	proof["add_darkness_none_darkened_unchanged"] = state.source_world_add_darkness_state(2, 2, [false, false, false, false], [9, 8, 7, 6]).get("data") == [9, 8, 7, 6]
	proof["add_darkness_dark_column_erodes_zero"] = state.source_world_add_darkness_state(3, 3, [true, false, false, true, false, false, true, false, false], [0, 0, 0, 0, 0, 0, 0, 0, 0]).get("data") == [0, 0, 0, 0, 0, 0, 0, 0, 0]
	proof["add_darkness_single_tile_darkened_five"] = state.source_world_add_darkness_state(1, 1, [true], [0]).get("data") == [5]
	proof["add_darkness_half_dark_row_gradient"] = state.source_world_add_darkness_state(6, 1, [true, true, true, false, false, false], [0, 0, 0, 0, 0, 0]).get("data") == [2, 1, 0, 0, 0, 0]
	proof["add_darkness_one_key"] = state.source_world_add_darkness_state(1, 1, [true], [0]).size() == 1
	proof["add_darkness_input_not_mutated"] = sevens[12] == 7 and center_dark[12] == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldAddDarknessProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
