extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}


	var blocks: Array = [
		{"name": "copper-wall", "is_wall": true, "is_vanilla": true, "size": 1, "insulated": false, "build_visibility": "shown", "is_door": false, "on_planet": true, "build_time": 6.0},
		{"name": "door", "is_wall": true, "is_vanilla": true, "size": 1, "insulated": false, "build_visibility": "shown", "is_door": true, "on_planet": true, "build_time": 1.0},
		{"name": "titanium-wall", "is_wall": true, "is_vanilla": true, "size": 1, "insulated": false, "build_visibility": "shown", "is_door": false, "on_planet": true, "build_time": 12.0},
		{"name": "plastanium-wall", "is_wall": true, "is_vanilla": true, "size": 1, "insulated": true, "build_visibility": "shown", "is_door": false, "on_planet": true, "build_time": 2.0},
		{"name": "thorium-wall", "is_wall": true, "is_vanilla": true, "size": 1, "insulated": false, "build_visibility": "shown", "is_door": false, "on_planet": true, "build_time": 18.0},
		{"name": "large-wall", "is_wall": true, "is_vanilla": true, "size": 2, "insulated": false, "build_visibility": "shown", "is_door": false, "on_planet": true, "build_time": 3.0},
		{"name": "mod-wall", "is_wall": true, "is_vanilla": false, "size": 1, "insulated": false, "build_visibility": "shown", "is_door": false, "on_planet": true, "build_time": 4.0},
		{"name": "hidden-wall", "is_wall": true, "is_vanilla": true, "size": 1, "insulated": false, "build_visibility": "hidden", "is_door": false, "on_planet": true, "build_time": 5.0},
		{"name": "offplanet-wall", "is_wall": true, "is_vanilla": true, "size": 1, "insulated": false, "build_visibility": "shown", "is_door": false, "on_planet": false, "build_time": 7.0},
		{"name": "not-wall", "is_wall": false, "is_vanilla": true, "size": 1, "insulated": false, "build_visibility": "shown", "is_door": false, "on_planet": true, "build_time": 8.0},
	]
	var result: Dictionary = state.source_base_generator_get_difficulty_wall_state(1, 0.5, blocks)
	proof["base_generator_get_difficulty_wall_select_predicate"] = result.get("selected") == ["copper-wall", "titanium-wall", "thorium-wall"]
	proof["base_generator_get_difficulty_wall_sort_build_time"] = result.get("selected")[0] == "copper-wall" and result.get("selected")[2] == "thorium-wall"
	proof["base_generator_get_difficulty_wall_frac_index"] = result.get("index") == 1 and result.get("wall") == "titanium-wall"
	var high: Dictionary = state.source_base_generator_get_difficulty_wall_state(1, 5.0, blocks)
	proof["base_generator_get_difficulty_wall_clamp_high"] = high.get("index") == 2 and high.get("wall") == "thorium-wall"
	var low: Dictionary = state.source_base_generator_get_difficulty_wall_state(1, -1.0, blocks)
	proof["base_generator_get_difficulty_wall_clamp_low"] = low.get("index") == 0 and low.get("wall") == "copper-wall"
	var empty: Dictionary = state.source_base_generator_get_difficulty_wall_state(3, 0.5, blocks)
	proof["base_generator_get_difficulty_wall_empty_null"] = empty.get("wall") == null and empty.get("index") == -1 and empty.get("selected").is_empty()
	var nan_result: Dictionary = state.source_base_generator_get_difficulty_wall_state(1, NAN, blocks)
	proof["base_generator_get_difficulty_wall_nan_zero"] = nan_result.get("index") == 0 and nan_result.get("wall") == "copper-wall"
	proof["base_generator_get_difficulty_wall_input_not_mutated"] = blocks.size() == 10 and blocks[0].get("name") == "copper-wall"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BaseGeneratorGetDifficultyWallProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
