extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}


	var part: Dictionary = {"name": "part-a"}
	var team: Dictionary = {"name": "wave"}
	var rand: Dictionary = {"seed": 7}
	var result: Dictionary = state.source_base_generator_try_place_state(part, 10, 20, team, rand, true)
	proof["base_generator_try_place_delegate_op"] = result.get("ops").size() == 1 and result.get("ops")[0][0] == "try_place"
	proof["base_generator_try_place_null_posc"] = result.get("ops")[0][6] == null
	proof["base_generator_try_place_result_true"] = result.get("result") == true
	var failed: Dictionary = state.source_base_generator_try_place_state(part, 10, 20, team, rand, false)
	proof["base_generator_try_place_result_false"] = failed.get("result") == false
	proof["base_generator_try_place_part_identity"] = is_same(result.get("ops")[0][1], part)
	proof["base_generator_try_place_team_identity"] = is_same(result.get("ops")[0][4], team)
	proof["base_generator_try_place_rand_identity"] = is_same(result.get("ops")[0][5], rand)
	proof["base_generator_try_place_coords_passthrough"] = result.get("ops")[0][2] == 10 and result.get("ops")[0][3] == 20

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BaseGeneratorTryPlaceProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
