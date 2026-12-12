extends Node

const state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- FogControl.hline(Bits, int, int, int) (N2718): core/src/mindustry/game/FogControl.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var empty: Array = []
	empty.resize(20)
	empty.fill(false)
	var basic: Array = state.source_fog_control_hline_state(empty.duplicate(), 5, 4, 1, 3, 1).get("bits")
	proof["hline_basic_range"] = basic.count(true) == 3 and basic[6] == true and basic[7] == true and basic[8] == true and basic[5] == false and basic[9] == false
	var swapped: Array = state.source_fog_control_hline_state(empty.duplicate(), 5, 4, 3, 1, 1).get("bits")
	proof["hline_swap"] = swapped == basic
	var clamp_left: Array = state.source_fog_control_hline_state(empty.duplicate(), 5, 4, -3, 2, 0).get("bits")
	proof["hline_clamp_left"] = clamp_left.count(true) == 3 and clamp_left[0] == true and clamp_left[2] == true and clamp_left[3] == false
	var clamp_right: Array = state.source_fog_control_hline_state(empty.duplicate(), 5, 4, 3, 99, 3).get("bits")
	proof["hline_clamp_right"] = clamp_right.count(true) == 2 and clamp_right[18] == true and clamp_right[19] == true and clamp_right[17] == false
	proof["hline_y_out"] = state.source_fog_control_hline_state(empty.duplicate(), 5, 4, 0, 4, 4).get("bits").count(true) == 0 and state.source_fog_control_hline_state(empty.duplicate(), 5, 4, 0, 4, -1).get("bits").count(true) == 0
	proof["hline_x_fully_out"] = state.source_fog_control_hline_state(empty.duplicate(), 5, 4, 5, 9, 0).get("bits").count(true) == 0 and state.source_fog_control_hline_state(empty.duplicate(), 5, 4, -9, -1, 0).get("bits").count(true) == 0
	var single: Array = state.source_fog_control_hline_state(empty.duplicate(), 5, 4, 2, 2, 2).get("bits")
	proof["hline_single_pixel"] = single.count(true) == 1 and single[12] == true
	var preset: Array = empty.duplicate()
	preset[0] = true
	preset[19] = true
	var kept: Array = state.source_fog_control_hline_state(preset, 5, 4, 1, 2, 0).get("bits")
	proof["hline_preserves_existing"] = kept.count(true) == 4 and kept[0] == true and kept[1] == true and kept[2] == true and kept[19] == true and preset.count(true) == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FogControlHlineProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
