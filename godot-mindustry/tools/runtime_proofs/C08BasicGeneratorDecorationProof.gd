extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var near: Array = [["air", null, "air", null], ["wall", "air", "air", "air"], ["air", "air", "air", "air"], ["air", "air", "air", "air"]]
	var result: Dictionary = state.source_basic_generator_decoration_state(2, 2, ["air", "air", "air", "rock"], ["deco", "deco", "deco", "deco"], [true, true, false, true], "air", 0.5, [true, true, true, true], near)
	var block: Array = result.get("block")
	proof["decoration_writes_floor_decoration"] = block[0] == "deco"
	proof["decoration_near_block_blocks"] = block[1] == "air" and result.get("near_checked") == 13 and result.get("chance_evaluated") == 3
	proof["decoration_near_air_ok"] = block[0] == "deco"
	proof["decoration_near_null_ok"] = block[0] == "deco"
	var no_chance: Dictionary = state.source_basic_generator_decoration_state(1, 1, ["air"], ["deco"], [true], "air", 0.5, [false], [["air", "air", "air", "air"]])
	proof["decoration_chance_false_keeps"] = no_chance.get("block")[0] == "air"
	proof["decoration_no_surface_keeps"] = block[2] == "air"
	proof["decoration_non_air_keeps"] = block[3] == "rock"
	proof["decoration_visited_x_major"] = result.get("visited") == [[0, 0], [0, 1], [1, 0], [1, 1]]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorDecorationProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
