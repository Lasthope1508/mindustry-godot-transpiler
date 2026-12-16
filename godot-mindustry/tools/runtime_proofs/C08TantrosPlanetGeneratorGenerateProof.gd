extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var floor: Array = []
	var block: Array = []
	var overlay: Array = []
	var wall: Array = []
	var noise: Array = []
	for i in 9:
		floor.append("redmat")
		block.append("air")
		overlay.append("air")
		wall.append("redmat-wall")
		noise.append(0.95)
	var darkness: Dictionary = {"1,1": 5.0}
	var r: Dictionary = state.source_tantros_planet_generator_generate_state(3, 3, floor, block, overlay, wall, darkness, noise)
	proof["wall_when_neighbor_dark"] = r.get("block")[0] == "redmat-wall" and r.get("block")[8] == "redmat-wall"
	proof["center_darkness_ignored"] = r.get("block")[4] == "air"
	var r2: Dictionary = state.source_tantros_planet_generator_generate_state(3, 3, floor, block, overlay, wall, {}, noise)
	proof["max_zero_no_wall"] = r2.get("block_sets") == 0
	var r3: Dictionary = state.source_tantros_planet_generator_generate_state(3, 3, floor, block, overlay, wall, {"1,1": NAN}, noise)
	proof["nan_darkness_no_wall"] = r3.get("block_sets") == 0
	var big_floor: Array = []
	var big_block: Array = []
	var big_overlay: Array = []
	var big_wall: Array = []
	var big_noise: Array = []
	for i in 35:
		big_floor.append("redmat")
		big_block.append("air")
		big_overlay.append("air")
		big_wall.append("redmat-wall")
		big_noise.append(0.0)
	var r4: Dictionary = state.source_tantros_planet_generator_generate_state(5, 7, big_floor, big_block, big_overlay, big_wall, {}, big_noise)
	proof["loadout_center_int_division"] = r4.get("ops") == [["place_launch_loadout", 2, 3]] and r.get("ops") == [["place_launch_loadout", 1, 1]]
	proof["noise_evaluated_every_tile"] = r.get("noise_evaluated") == 9 and r2.get("noise_evaluated") == 9
	proof["block_sets_count_changed_only"] = r.get("block_sets") == 8
	proof["floor_overlay_passthrough"] = r.get("floor") == floor and r.get("overlay") == overlay

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TantrosPlanetGeneratorGenerateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
