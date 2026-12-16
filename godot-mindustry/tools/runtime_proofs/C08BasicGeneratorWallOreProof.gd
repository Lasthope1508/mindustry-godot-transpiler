extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var block: Array = []
	var ore: Array = []
	var noise: Array = []
	for i in range(12):
		block.append("src")
		ore.append("none")
		noise.append(0.9)
	block[0] = "air"
	var r: Dictionary = state.source_basic_generator_wall_ore_state(4, 3, block, ore, "src", "dest", false, 1.0, 0.5, noise, "air")
	var out: Array = r.get("block")
	proof["dest_replaces_src"] = out[4] == "dest" and out[1] == "dest" and out[5] == "dest"
	proof["live_neighbor_mutation"] = out[8] == "src" and out[9] == "src" and out[2] == "src"
	proof["air_gate"] = out[0] == "air"
	proof["noise_short_circuit"] = r.get("noise_evaluated") == 3
	var r2: Dictionary = state.source_basic_generator_wall_ore_state(2, 1, ["src", "air"], ["none", "none"], "src", "dest", true, 1.0, 0.5, [0.9, 0.9], "air")
	proof["overlay_variant"] = r2.get("ore")[0] == "dest"
	proof["overlay_block_unchanged"] = r2.get("block")[0] == "src"
	var r3: Dictionary = state.source_basic_generator_wall_ore_state(2, 1, ["src", "air"], ["none", "none"], "src", "dest", false, 1.0, 0.5, [0.5, 0.9], "air")
	proof["strict_thresh"] = r3.get("block")[0] == "src"
	proof["visited_count"] = r.get("visited").size() == 12 and r.get("visited")[0] == [0, 0]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorWallOreProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
