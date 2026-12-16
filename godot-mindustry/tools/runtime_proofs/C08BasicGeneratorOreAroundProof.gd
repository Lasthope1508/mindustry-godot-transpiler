extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var block: Array = []
	var surface: Array = []
	var overlay: Array = []
	var noise: Array = []
	for i in range(15):
		block.append("air")
		surface.append(true)
		overlay.append("none")
		noise.append(0.9)
	block[9] = "wall"
	surface[0] = false
	noise[6] = 0.5
	var r: Dictionary = state.source_basic_generator_ore_around_state(5, 3, block, surface, overlay, "ore-copper", 5, "wall", "air", 2, 1.0, 0.5, noise)
	var out: Array = r.get("overlay")
	proof["overlay_near_wall"] = out[7] == "ore-copper" and out[3] == "ore-copper" and out[8] == "ore-copper" and out[13] == "ore-copper" and out[4] == "ore-copper" and out[14] == "ore-copper"
	proof["strict_thresh"] = out[6] == "none"
	proof["no_surface_skip"] = out[0] == "none"
	proof["wall_tile_untouched"] = out[9] == "none"
	proof["far_tile_untouched"] = out[10] == "none" and out[12] == "none"
	proof["noise_short_circuit"] = r.get("noise_evaluated") == 13
	var r0: Dictionary = state.source_basic_generator_ore_around_state(5, 3, block, surface, overlay, "ore-copper", 5, "wall", "air", 0, 1.0, 0.5, noise)
	proof["radius_zero_never_found"] = not ("ore-copper" in r0.get("overlay"))
	proof["visited_order"] = r.get("visited")[0] == [0, 0] and r.get("visited")[1] == [0, 1] and r.get("visited").size() == 15

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorOreAroundProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
