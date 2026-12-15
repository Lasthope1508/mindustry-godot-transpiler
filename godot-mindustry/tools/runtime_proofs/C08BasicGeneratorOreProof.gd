extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var result: Dictionary = state.source_basic_generator_ore_state(2, 2, ["none", "none", "none", "none"], ["src", "other", "src", "src"], "dest", "src", 1.0, 0.5, [0.9, 0.9, 0.63, 0.9], [0.95, 0.95, 0.95, 0.6849999])
	var ore: Array = result.get("ore")
	proof["ore_match_writes_dest"] = ore[0] == "dest"
	proof["ore_floor_mismatch_skips"] = ore[1] == "none"
	var scaled: Dictionary = state.source_basic_generator_ore_state(1, 1, ["none"], ["src"], "dest", "src", 1.0, 2.0, [0.9], [0.95])
	proof["ore_thresh_scales_both"] = scaled.get("ore")[0] == "none"
	proof["ore_first_threshold_strict"] = ore[2] == "none"
	proof["ore_second_threshold_strict"] = ore[3] == "none"
	proof["ore_no_match_keeps"] = ore[1] == "none" and ore[2] == "none" and ore[3] == "none"
	proof["ore_visited_x_major"] = result.get("visited") == [[0, 0], [0, 1], [1, 0], [1, 1]]
	proof["ore_second_noise_short_circuit"] = result.get("noise_second_evaluated") == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorOreProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
