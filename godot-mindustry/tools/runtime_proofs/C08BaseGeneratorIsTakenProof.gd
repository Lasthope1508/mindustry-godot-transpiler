extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var core: Dictionary = state.source_base_generator_is_taken_state(3, 4.0, 10, 20, 8, true, 100.0, [])
	proof["enemy_core_short_circuits"] = core.get("is_taken") == true and core.get("visited").is_empty()
	proof["center_and_radius_args"] = core.get("center_x") == 84.0 and core.get("center_y") == 164.0 and core.get("radius") == 108.0 and core.get("ops")[0] == ["any_enemy_cores_within", 84.0, 164.0, 108.0]
	var scan: Dictionary = state.source_base_generator_is_taken_state(4, 0.0, 10, 10, 8, false, 0.0, [])
	proof["offset_truncating_division"] = scan.get("visited")[0] == [8, 8]
	proof["pad_ring_visited_order"] = scan.get("visited").size() == 36 and scan.get("visited")[35] == [13, 13]
	var hit: Dictionary = state.source_base_generator_is_taken_state(2, 0.0, 5, 5, 8, false, 0.0, [[4, 6]])
	proof["overlap_stops_at_first"] = hit.get("is_taken") == true and hit.get("visited") == [[4, 4], [4, 5], [4, 6]]
	proof["no_overlap_false_full_scan"] = scan.get("is_taken") == false and scan.get("visited").size() == 36
	var one: Dictionary = state.source_base_generator_is_taken_state(1, 0.0, 3, 3, 8, false, 0.0, [])
	proof["size1_footprint_3x3"] = one.get("visited").size() == 9 and one.get("visited")[0] == [2, 2] and one.get("visited")[8] == [4, 4]
	proof["visited_dx_outer_dy_inner"] = one.get("visited")[1] == [2, 3] and one.get("visited")[3] == [3, 2]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BaseGeneratorIsTakenProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
