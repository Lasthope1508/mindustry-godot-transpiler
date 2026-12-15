extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var noise: Array = []
	var block: Array = []
	for i in range(121):
		noise.append(0.4)
		block.append("keep")
	var result: Dictionary = state.source_basic_generator_terrain_state(11, 11, block, "dst", 1.0, 2.0, 0.0, noise)
	var rocks: Array = result.get("rocks")
	var out_block: Array = result.get("block")
	proof["terrain_rocks_formula"] = absf(float(rocks[60]) - 0.8) < 0.000001
	var centre: Dictionary = state.source_basic_generator_terrain_state(11, 11, block, "dst", 1.0, 0.0, 2.0, noise)
	proof["terrain_centre_distance"] = absf(float(centre.get("rocks")[0]) - 2.080880) < 0.0001 and absf(float(centre.get("rocks")[60]) - 0.128565) < 0.00001
	proof["terrain_edge_bonus"] = absf(float(rocks[55]) - 1.466667) < 0.00001 and out_block[55] == "dst"
	proof["terrain_edge_bonus_fades"] = float(rocks[56]) < float(rocks[55]) and absf(float(rocks[56]) - 1.333333) < 0.00001
	proof["terrain_no_bonus_at_transition"] = absf(float(rocks[60]) - 0.8) < 0.000001
	var strict_noise: Array = []
	for i in range(121):
		strict_noise.append(0.9)
	var strict: Dictionary = state.source_basic_generator_terrain_state(11, 11, block, "dst", 1.0, 1.0, 0.0, strict_noise)
	proof["terrain_threshold_strict"] = strict.get("block")[60] == "keep" and strict.get("block")[55] == "dst"
	proof["terrain_below_keeps_block"] = out_block[60] == "keep"
	proof["terrain_visited_x_major"] = result.get("visited")[0] == [0, 0] and result.get("visited")[1] == [0, 1] and result.get("visited").size() == 121

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorTerrainProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
