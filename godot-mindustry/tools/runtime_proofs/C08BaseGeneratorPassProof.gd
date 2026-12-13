extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- BaseGenerator.pass(Cons<Tile>) (N2749, core/src/mindustry/maps/generators/BaseGenerator.java)
	var empty: Dictionary = state.source_base_generator_pass_state([], 21, 21, 21, 21)
	proof["pass_empty_cores_throws"] = empty.get("throws") == true and empty.get("visited").is_empty()
	var small: Dictionary = state.source_base_generator_pass_state([[10, 10]], 21, 21, 21, 21)
	var visited: Array = small.get("visited")
	proof["pass_visited_order"] = visited[0] == [0, 0] and visited[1] == [0, 1] and visited[21] == [1, 0]
	var big: Dictionary = state.source_base_generator_pass_state([[200, 200]], 500, 500, 500, 500)
	proof["pass_within_strict"] = big.get("visited").has([379, 200]) and not big.get("visited").has([380, 200]) and big.get("visited").has([200, 200])
	proof["pass_clamp_bounds"] = visited.has([0, 0]) and visited.has([20, 20]) and small.get("throws") == false
	var two: Dictionary = state.source_base_generator_pass_state([[200, 200], [0, 0]], 500, 500, 500, 500)
	proof["pass_first_core_only"] = two.get("visited").has([379, 200]) and not two.get("visited").has([0, 0])
	var partial: Dictionary = state.source_base_generator_pass_state([[10, 10]], 21, 21, 5, 5)
	proof["pass_getn_throws_partial"] = partial.get("throws") == true and partial.get("visited").size() == 5 and partial.get("visited")[4] == [0, 4]
	proof["pass_count_matches"] = small.get("count") == 441 and visited.size() == 441
	proof["pass_result_keys"] = small.keys() == ["visited", "count", "throws"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BaseGeneratorPassProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
