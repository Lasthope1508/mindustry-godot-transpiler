extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var floor_in: Array = ["sand", "sand", "sand", "sand", "sand", "sand"]
	var r: Dictionary = state.source_basic_generator_noise_block_state(3, 2, floor_in, ["rock", "air", "rock", "air", "rock", "air"], "grass", "tree", 4, 0.7, 10.0, 0.5, [0.9, 0.9, 0.5, 0.1, 0.51, 0.49], [true, false, true, false, true, false])
	proof["floor_set"] = r.get("floor")[0] == "grass" and r.get("floor")[1] == "grass"
	proof["solid_block_set"] = r.get("block")[0] == "tree"
	proof["nonsolid_block_kept"] = r.get("block")[1] == "air"
	proof["strict_threshold"] = r.get("floor")[2] == "sand" and r.get("block")[2] == "rock"
	proof["below_threshold_kept"] = r.get("floor")[3] == "sand" and r.get("floor")[5] == "sand"
	proof["above_threshold_set"] = r.get("floor")[4] == "grass" and r.get("block")[4] == "tree"
	proof["visited_order"] = r.get("visited")[0] == [0, 0] and r.get("visited")[1] == [0, 1] and r.get("visited").size() == 6
	proof["input_not_mutated"] = floor_in[0] == "sand"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorNoiseBlockProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
