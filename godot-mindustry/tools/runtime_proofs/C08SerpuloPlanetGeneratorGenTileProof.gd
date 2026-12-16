extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_serpulo_planet_generator_gen_tile_state(3, Vector3(1, 2, 3), "dark-panel-6", "panel6-wall", "panel3-wall", 0.0)
	proof["dark_panel6_swapped"] = r.get("floor") == "dark-panel-3" and r.get("swapped") == true
	proof["panel3_wall_used"] = r.get("block") == "panel3-wall"
	var r2: Dictionary = state.source_serpulo_planet_generator_gen_tile_state(3, Vector3(1, 2, 3), "sand", "sand-wall", "panel3-wall", 0.0)
	proof["other_floor_kept"] = r2.get("floor") == "sand" and r2.get("block") == "sand-wall" and r2.get("swapped") == false
	var r3: Dictionary = state.source_serpulo_planet_generator_gen_tile_state(3, Vector3(1, 2, 3), "sand", "sand-wall", "panel3-wall", 0.31)
	var r4: Dictionary = state.source_serpulo_planet_generator_gen_tile_state(3, Vector3(1, 2, 3), "sand", "sand-wall", "panel3-wall", 0.310001)
	proof["ridged_strict"] = r3.get("block") == "sand-wall" and r4.get("block") == "air"
	proof["air_overrides_wall"] = r4.get("block") == "air" and r2.get("block") == "sand-wall"
	proof["get_block_visual_only_false"] = r.get("ops")[0][0] == "get_block" and r.get("ops")[0][2] == false
	proof["ridged_ops_params"] = r.get("ops")[1][0] == "ridged_noise3d" and r.get("ops")[1][1] == 4 and r.get("ops")[1][5] == 2 and r.get("ops")[1][6] == 22
	var r5: Dictionary = state.source_serpulo_planet_generator_gen_tile_state(3, Vector3(1, 2, 3), "dark-panel-6", "panel6-wall", "panel3-wall", 0.5)
	proof["floor_kept_when_air"] = r5.get("floor") == "dark-panel-3" and r5.get("block") == "air"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SerpuloPlanetGeneratorGenTileProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
