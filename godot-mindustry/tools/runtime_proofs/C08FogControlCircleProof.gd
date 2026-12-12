extends Node

const state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- FogControl.circle(Bits, int, int, int) (N2718): core/src/mindustry/game/FogControl.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var empty7: Array = []
	empty7.resize(49)
	empty7.fill(false)
	var r0: Array = state.source_fog_control_circle_state(empty7.duplicate(), 7, 7, 3, 3, 0).get("bits")
	proof["circle_radius0_single"] = r0.count(true) == 1 and r0[24] == true
	var r1: Array = state.source_fog_control_circle_state(empty7.duplicate(), 7, 7, 3, 3, 1).get("bits")
	proof["circle_radius1_cross"] = r1.count(true) == 5 and r1[17] == true and r1[23] == true and r1[24] == true and r1[25] == true and r1[31] == true and r1[16] == false
	var r2: Array = state.source_fog_control_circle_state(empty7.duplicate(), 7, 7, 3, 3, 2).get("bits")
	proof["circle_radius2_shape"] = r2.count(true) == 21 and r2[9] == true and r2[11] == true and r2[12] == false and r2[39] == true and r2[40] == false
	var empty9: Array = []
	empty9.resize(81)
	empty9.fill(false)
	var r3: Array = state.source_fog_control_circle_state(empty9.duplicate(), 9, 9, 4, 4, 3).get("bits")
	proof["circle_radius3_shape"] = r3.count(true) == 37 and r3[12] == true and r3[14] == true and r3[15] == false and r3[68] == true and r3[69] == false
	var empty5: Array = []
	empty5.resize(25)
	empty5.fill(false)
	var corner: Array = state.source_fog_control_circle_state(empty5.duplicate(), 5, 5, 0, 0, 2).get("bits")
	proof["circle_clipped_corner"] = corner.count(true) == 8 and corner[0] == true and corner[2] == true and corner[3] == false and corner[11] == true and corner[12] == false
	var outside: Array = state.source_fog_control_circle_state(empty5.duplicate(), 5, 5, 20, 20, 2).get("bits")
	proof["circle_fully_outside"] = outside.count(true) == 0
	var neg: Array = state.source_fog_control_circle_state(empty7.duplicate(), 7, 7, 3, 3, -1).get("bits")
	proof["circle_negative_radius"] = neg.count(true) == 5 and neg[17] == true and neg[24] == true and neg[31] == true
	var huge: Array = state.source_fog_control_circle_state(empty5.duplicate(), 5, 5, 2, 2, 10).get("bits")
	proof["circle_huge_radius_fills"] = huge.count(true) == 25

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FogControlCircleProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
