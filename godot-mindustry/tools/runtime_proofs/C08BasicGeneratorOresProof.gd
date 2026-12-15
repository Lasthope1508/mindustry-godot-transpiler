extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var result: Dictionary = state.source_basic_generator_ores_state(2, 2, ["none", "none", "none", "none"], [true, true, false, true], ["ore-a", "ore-b"], [[0.9, 0.9], [0.9, 0.5], [0.9, 0.9], [0.9, 0.9]], [[0.95, 0.95], [0.95, 0.95], [0.95, 0.95], [0.87, 0.5]])
	var ore: Array = result.get("ore")
	proof["ores_last_entry_wins"] = ore[0] == "ore-b" and ore[1] == "ore-a"
	var single: Dictionary = state.source_basic_generator_ores_state(1, 1, ["none"], [true], ["ore-a", "ore-b"], [[0.9, 0.9]], [[0.95, 0.95]])
	proof["ores_break_stops_scan"] = single.get("noise_second_evaluated") == 1
	proof["ores_no_surface_skips"] = ore[2] == "none"
	var strict_first: Dictionary = state.source_basic_generator_ores_state(1, 1, ["none"], [true], ["ore-a"], [[0.76]], [[0.95]])
	proof["ores_first_threshold_strict"] = strict_first.get("ore")[0] == "none" and strict_first.get("noise_second_evaluated") == 0
	var strict_second: Dictionary = state.source_basic_generator_ores_state(1, 1, ["none"], [true], ["ore-a"], [[0.9]], [[0.87]])
	proof["ores_second_threshold_strict"] = strict_second.get("ore")[0] == "none"
	proof["ores_no_match_keeps"] = ore[3] == "none"
	proof["ores_visited_x_major"] = result.get("visited") == [[0, 0], [0, 1], [1, 0], [1, 1]]
	proof["ores_second_noise_short_circuit"] = result.get("noise_second_evaluated") == 4

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorOresProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
