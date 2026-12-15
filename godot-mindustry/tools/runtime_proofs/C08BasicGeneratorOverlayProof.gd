extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var result: Dictionary = state.source_basic_generator_overlay_state(2, 2, ["none", "none", "none", "none"], "sand", "ore-x", 0.5, 2, 0.7, 40.0, 0.5, [0.9, 0.5, 0.9, 0.9], [true, true, false, true], ["sand", "sand", "sand", "stone"])
	var ore: Array = result.get("ore")
	proof["overlay_match_writes_block"] = ore[0] == "ore-x"
	proof["overlay_noise_threshold_strict"] = ore[1] == "none"
	proof["overlay_chance_false_keeps"] = ore[2] == "none"
	proof["overlay_floor_mismatch_keeps"] = ore[3] == "none"
	proof["overlay_chance_short_circuit"] = result.get("chance_evaluated") == 3
	proof["overlay_no_match_keeps"] = ore[1] == "none" and ore[2] == "none" and ore[3] == "none"
	proof["overlay_visited_x_major"] = result.get("visited") == [[0, 0], [0, 1], [1, 0], [1, 1]]
	var other: Dictionary = state.source_basic_generator_overlay_state(2, 2, ["none", "none", "none", "none"], "sand", "ore-x", 0.1, 9, 0.1, 3.0, 0.5, [0.9, 0.5, 0.9, 0.9], [true, true, false, true], ["sand", "sand", "sand", "stone"])
	proof["overlay_params_carried"] = other.get("ore") == ore

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorOverlayProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
