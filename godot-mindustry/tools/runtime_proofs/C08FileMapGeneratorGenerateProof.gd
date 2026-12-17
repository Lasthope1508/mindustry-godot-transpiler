extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var center: Array = [{"x": 5, "y": 5, "pos": 100, "overlay_spawn": false, "overlay_item_drop": false, "is_center": true, "block_is_core": true, "team_default": true, "build_is_core": true, "build_pos": 100}]
	var n: Dictionary = state.source_file_map_generator_generate_state(false, "", true, 0, center, true, "core-shard", "", false, true, false)
	proof["file_map_null_throws"] = n.get("threw") == "Generator has null map, cannot be used." and n.get("ops").is_empty()
	var r: Dictionary = state.source_file_map_generator_generate_state(true, "map.msav", true, 0, center, true, "core-shard", "", false, true, false)
	proof["file_map_load_sequence"] = r.get("ops")[0] == ["set_generating", false] and r.get("ops")[1][0] == "saveio_load" and r.get("ops")[2] == ["set_generating", true] and r.get("ops")[3] == ["restore_sector"]
	proof["file_map_center_core"] = r.get("any_cores") == true and r.get("state_map_set") == true and r.get("core_type_to_use") == "core-shard"
	var e: Dictionary = state.source_file_map_generator_generate_state(true, "map.msav", true, 0, [], true, "core-shard", "", false, true, false)
	proof["file_map_no_core_throws"] = e.get("threw") == "All maps must have a core." and e.get("state_map_set") == false
	var over: Array = [{"x": 1, "y": 1, "pos": 50, "overlay_spawn": false, "overlay_item_drop": false, "is_center": false, "block_is_core": false, "team_default": true, "build_is_core": false, "build_pos": 50}, {"x": 2, "y": 2, "pos": 60, "overlay_spawn": false, "overlay_item_drop": false, "is_center": true, "block_is_core": true, "team_default": true, "build_is_core": true, "build_pos": 60}]
	var o: Dictionary = state.source_file_map_generator_generate_state(true, "map.msav", true, 50, over, false, "core-shard", "core-foundation", true, true, false)
	proof["file_map_override_places_core"] = o.get("ops").has(["set_block", 1, 1, "core-foundation"]) and o.get("core_type_to_use") == "core-foundation"
	proof["file_map_override_removes_other"] = o.get("ops").has(["remove_tile", 2, 2])
	proof["file_map_items_short_circuit"] = o.get("planet_evaluated") == false and o.get("ops").has(["items_clear_add_loadout", 1, 1])
	proof["file_map_keys"] = r.keys() == ["ops", "any_cores", "core_type_to_use", "threw", "state_map_set", "planet_evaluated"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FileMapGeneratorGenerateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
