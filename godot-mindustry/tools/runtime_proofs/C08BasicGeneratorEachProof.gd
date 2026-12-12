extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- BasicGenerator.each(Intc2) (N2725): core/src/mindustry/maps/generators/BasicGenerator.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var grid: Dictionary = state.source_basic_generator_each_state(2, 3)
	proof["each_x_major_order"] = grid["visited"] == [[0, 0], [0, 1], [0, 2], [1, 0], [1, 1], [1, 2]]
	proof["each_count"] = grid["count"] == 6
	var zero_w: Dictionary = state.source_basic_generator_each_state(0, 3)
	proof["each_zero_width"] = zero_w["visited"] == [] and zero_w["count"] == 0
	var neg_h: Dictionary = state.source_basic_generator_each_state(2, -1)
	proof["each_negative_height"] = neg_h["visited"] == [] and neg_h["count"] == 0
	var single: Dictionary = state.source_basic_generator_each_state(1, 1)
	proof["each_single"] = single["visited"] == [[0, 0]] and single["count"] == 1
	var wide: Dictionary = state.source_basic_generator_each_state(3, 1)
	proof["each_wide_order"] = wide["visited"] == [[0, 0], [1, 0], [2, 0]]
	var tall: Dictionary = state.source_basic_generator_each_state(1, 3)
	proof["each_tall_order"] = tall["visited"] == [[0, 0], [0, 1], [0, 2]]
	proof["each_two_keys"] = grid.size() == 2 and grid.has("visited") and grid.has("count")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorEachProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
