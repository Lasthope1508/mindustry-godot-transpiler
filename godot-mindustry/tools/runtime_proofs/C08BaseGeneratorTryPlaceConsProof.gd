extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var team: Dictionary = {"name": "wave"}
	var part: Dictionary = {"schematic": "schem", "schematic_width": 5, "schematic_height": 3, "center_x": 3, "center_y": 1, "required_is_item": true, "required_item": "copper", "result_width": 3, "result_height": 5}
	var drill_tile: Dictionary = {"x": 0, "y": 0, "block": "drill", "is_taken": false, "is_oil_extractor": false, "oil_sum": 0.0, "is_drill": true, "is_taken_again": false,
		"iterate_taken": [{"ex": 8, "ey": 9, "placed_null": false, "placed_id": "floor1", "placed_has_surface": true, "rand_id": "floor2", "rand_has_surface": true, "rand_dx": 1, "rand_dy": -1},
			{"ex": 8, "ey": 10, "placed_null": true, "placed_id": "none", "placed_has_surface": true, "rand_id": "floor3", "rand_has_surface": true, "rand_dx": 0, "rand_dy": 0}],
		"build_present": true, "build_id": "b0", "build_block_matches": true, "build_item_capacity": 50}
	var result: Dictionary = state.source_base_generator_try_place_cons_state(part, 10, 20, team, 1, [drill_tile], false, true)
	var ops: Array = result.get("ops")
	# axis (2,1); center (3,1) rotated 90 CCW around axis -> (2,2); corner (8,18)
	proof["base_generator_try_place_cons_corner_math"] = result.get("axis") == [2, 1] and result.get("cx") == 8 and result.get("cy") == 18 and ops[0] == ["rotate", "schem", 1]
	proof["base_generator_try_place_cons_posc_after_validation"] = ops.has(["posc", 8, 18]) and ops.find(["posc", 8, 18]) > ops.find(["is_taken", "drill", 8, 18, false])
	proof["base_generator_try_place_cons_drill_ore_set"] = ops.has(["set", "floor1", "copper"]) and ops.has(["set", "floor2", "copper"]) and not ops.has(["set", "floor3", "copper"])
	proof["base_generator_try_place_cons_place_and_fill"] = result.get("result") == true and ops.has(["place", 9, 20, team, false]) and ops.has(["items_add", "b0", "copper", 50])

	var taken_tile: Dictionary = drill_tile.duplicate()
	taken_tile["is_taken"] = true
	var rejected: Dictionary = state.source_base_generator_try_place_cons_state(part, 10, 20, team, 1, [taken_tile], false, true)
	proof["base_generator_try_place_cons_validation_reject"] = rejected.get("result") == false and not rejected.get("ops").has(["posc", 8, 18])

	var oil_tile: Dictionary = {"x": 1, "y": 1, "block": "oil-extractor", "is_taken": false, "is_oil_extractor": true, "oil_sum": 0.001, "is_drill": false, "is_taken_again": false, "iterate_taken": [], "build_present": false, "build_id": "", "build_block_matches": false, "build_item_capacity": 0}
	var oil_rejected: Dictionary = state.source_base_generator_try_place_cons_state(part, 10, 20, team, 1, [oil_tile], false, false)
	var oil_ok_tile: Dictionary = oil_tile.duplicate()
	oil_ok_tile["oil_sum"] = 0.002
	var oil_ok: Dictionary = state.source_base_generator_try_place_cons_state(part, 10, 20, team, 1, [oil_ok_tile], false, false)
	proof["base_generator_try_place_cons_oil_extractor_rule"] = oil_rejected.get("result") == false and oil_ok.get("result") == true

	var insane: Dictionary = state.source_base_generator_try_place_cons_state(part, 10, 20, team, 1, [taken_tile], true, false)
	proof["base_generator_try_place_cons_insanity_skips_validation"] = insane.get("result") == true and not insane.get("ops").has(["is_taken", "drill", 8, 18, true])

	var no_item_part: Dictionary = part.duplicate()
	no_item_part["required_is_item"] = false
	var no_item: Dictionary = state.source_base_generator_try_place_cons_state(no_item_part, 10, 20, team, 1, [drill_tile], false, false)
	proof["base_generator_try_place_cons_required_not_item"] = no_item.get("result") == true and not no_item.get("ops").has(["set", "floor1", "copper"]) and not no_item.get("ops").has(["items_add", "b0", "copper", 50])

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BaseGeneratorTryPlaceConsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
