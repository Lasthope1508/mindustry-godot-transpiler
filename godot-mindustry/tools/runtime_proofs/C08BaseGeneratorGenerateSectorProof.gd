extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var team: Dictionary = {"name": "wave"}
	var cores: Array = [{"id": "c0", "x": 10, "y": 10, "item_capacity": 100}]
	var early: Dictionary = state.source_base_generator_generate_sector_state("tiles", cores, "spawn", team, 7, 0.5, true, [], [], [], "wall", "wall-large", [], [], [])
	proof["base_generator_generate_sector_early_return"] = early.get("returned_early") == true and early.get("ops").is_empty()

	var pass_tiles: Array = [
		[
			{"id": "t1", "x": 1, "y": 1, "always_replace": false},
			{"id": "t2", "x": 2, "y": 2, "always_replace": true, "overlay_item_drop": "copper", "drop": "copper", "chance_drop": false, "liquid_drop": null, "chance_liquid": false, "chance_resource": true, "parts_empty": false, "part": "drill-part", "part_range": 0.1, "chance_else": false, "else_part": "misc", "else_random": 0.25},
			{"id": "t3", "x": 3, "y": 3, "always_replace": true, "overlay_item_drop": null, "drop": null, "chance_drop": false, "liquid_drop": "oil", "chance_liquid": true, "chance_resource": false, "parts_empty": false, "part": "oil-part", "part_range": 0.0, "chance_else": true, "else_part": "misc", "else_random": 0.25},
			{"id": "t4", "x": 4, "y": 4, "always_replace": true, "overlay_item_drop": null, "drop": "lead", "chance_drop": false, "liquid_drop": null, "chance_liquid": true, "chance_resource": true, "parts_empty": false, "part": "lead-part", "part_range": 0.0, "chance_else": false, "else_part": "misc2", "else_random": 0.5},
		],
		[],
		[],
	]
	var wall_tiles: Array = [
		{"id": "w1", "always_replace": true, "neighbors_d4": [null, {"is_payload": true}], "neighbors_d8": [{"angle_dist": 0.0, "team_match": true, "is_wall": false, "is_shock_mine": false}]},
		{"id": "w2", "always_replace": true, "neighbors_d4": [null, {"is_payload": false}], "neighbors_d8": [{"angle_dist": 71.0, "team_match": true, "is_wall": false, "is_shock_mine": false}, {"angle_dist": 70.0, "team_match": true, "is_wall": false, "is_shock_mine": false}]},
		{"id": "w3", "always_replace": false, "neighbors_d4": [], "neighbors_d8": []},
	]
	var wall_cell: Dictionary = {"size": 1, "is_wall_block": true, "always_replace": false}
	var open_cell: Dictionary = {"size": 1, "is_wall_block": false, "always_replace": true}
	var large_wall_tiles: Array = [
		{"id": "l1", "cells": [wall_cell, wall_cell, wall_cell, open_cell]},
		{"id": "l2", "cells": [null, wall_cell, wall_cell, wall_cell]},
		{"id": "l3", "cells": [wall_cell, wall_cell, open_cell, open_cell]},
	]
	var path_tiles: Array = [[
		{"id": "p1", "within": false, "team_wave": true, "neighbors_d8": [{"id": "n1", "team_wave": true}, null, {"id": "n2", "team_wave": false}]},
		{"id": "p2", "within": true, "team_wave": true, "neighbors_d8": [{"id": "n3", "team_wave": true}]},
	]]
	var result: Dictionary = state.source_base_generator_generate_sector_state("tiles", cores, "spawn", team, 7, 0.5, false,
		[{"schematic": "core-schem", "range_result": 0.2}], ["copper", "lead"], pass_tiles, "wall", "wall-large", wall_tiles, large_wall_tiles, path_tiles)
	var ops: Array = result.get("ops")
	proof["base_generator_generate_sector_seed_and_walls"] = ops[0] == ["set_seed", 7] and ops[1] == ["next_double"] and ops[2][0] == "get_difficulty_wall" and ops[2][1] == 1 and ops[3][1] == 2 and result.get("passes") == 3 and absf(float(result.get("base_chance")) - 1.4) < 0.0001
	proof["base_generator_generate_sector_core_loadout_items"] = ops.has(["clear_overlay", "c0"]) and ops.has(["place_loadout", "core-schem", 0.5, 10, 10, team, false]) and ops.has(["items_add", "c0", "copper", 100]) and ops.has(["items_add", "c0", "lead", 100])
	var chance_kinds: Array = []
	for op in ops:
		if op[0] == "chance":
			chance_kinds.append(op[1])
	proof["base_generator_generate_sector_pass_chance_short_circuit"] = chance_kinds == ["resource", "liquid", "resource", "else", "drop", "else"] and ops.has(["for_resource", "copper"]) and ops.any(func(op): return op[0] == "try_place" and op[1] == "drill-part" and absf(float(op[2]) - 0.6) < 0.000001 and op[3] == 2 and op[4] == 2)
	proof["base_generator_generate_sector_pass_else_branch"] = ops.has(["try_place", "misc", 0.25, 3, 3, team]) and not ops.has(["for_resource", "oil"])
	proof["base_generator_generate_sector_small_walls"] = ops.has(["set_block", "w2", "wall", team]) and not ops.has(["set_block", "w1", "wall", team]) and not ops.has(["set_block", "w3", "wall", team])
	proof["base_generator_generate_sector_large_walls"] = ops.has(["set_block", "l1", "wall-large", team]) and not ops.has(["set_block", "l2", "wall-large", team]) and not ops.has(["set_block", "l3", "wall-large", team])
	proof["base_generator_generate_sector_path_clear"] = ops.has(["set_block", "p1", "air"]) and ops.has(["set_block", "n1", "air"]) and not ops.has(["set_block", "n2", "air"]) and not ops.has(["set_block", "p2", "air"]) and not ops.has(["set_block", "n3", "air"])

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BaseGeneratorGenerateSectorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
