extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _cell(cx: int, cy: int, building: Variant) -> Dictionary:
	return {"cx": cx, "cy": cy, "building": building}


func _building(block: Variant, tile_x: int, tile_y: int, pos: int) -> Dictionary:
	return {"discovered": true, "was_visible": true, "block": block, "current": null, "is_construct": false, "tile_x": tile_x, "tile_y": tile_y, "pos": pos, "config": "cfg", "last_config": "last", "rotation": 200}


func _ready() -> void:
	var proof: Dictionary = {}
	var norm := {"x": 0, "y": 0, "x2": 9, "y2": 9}
	var empty: Dictionary = state.source_schematics_create_state(0, 0, 9, 9, true, "sharded", norm, 64, [_cell(1, 1, null)])
	proof["schematics_create_headless_team_null"] = empty.get("team") == null and empty.get("ops") == [["normalize_area", 0, 0, 9, 9, 0, false, 64]]
	proof["schematics_create_not_found_1x1"] = empty.get("found") == false and empty.get("schematic", {}).get("width") == 1 and empty.get("schematic", {}).get("height") == 1 and empty.get("schematic", {}).get("tiles", [1]).is_empty()
	var odd := {"name": "odd", "size": 3, "visible": true, "is_core": false}
	var even := {"name": "even", "size": 4, "visible": true, "is_core": false}
	var cells: Array = [_cell(5, 5, _building(odd, 5, 5, 100)), _cell(2, 8, _building(even, 2, 8, 200))]
	var r: Dictionary = state.source_schematics_create_state(0, 0, 9, 9, false, "sharded", norm, 64, cells)
	# odd size3: bot=-1 top=1 -> 4..6; even size4: bot=-1 top=2 -> x 1..4, y 7..10
	proof["schematics_create_bounds_even_odd"] = r.get("bounds") == [1, 4, 6, 10] and r.get("schematic", {}).get("width") == 6 and r.get("schematic", {}).get("height") == 7 and r.get("team") == "sharded"
	var hidden := _building(odd, 5, 5, 300)
	hidden["discovered"] = false
	var invisible := _building({"name": "inv", "size": 1, "visible": false, "is_core": false}, 6, 6, 400)
	var r2: Dictionary = state.source_schematics_create_state(0, 0, 9, 9, false, "sharded", norm, 64, [_cell(5, 5, hidden), _cell(6, 6, invisible)])
	proof["schematics_create_undiscovered_skipped"] = r2.get("found") == false and r2.get("schematic", {}).get("tiles", [1]).is_empty()
	var core := _building({"name": "core", "size": 3, "visible": false, "is_core": true}, 5, 5, 500)
	var r3: Dictionary = state.source_schematics_create_state(0, 0, 9, 9, false, "sharded", norm, 64, [_cell(5, 5, core)])
	proof["schematics_create_core_invisible_included"] = r3.get("found") == true and r3.get("schematic", {}).get("tiles", []).size() == 1
	var dup: Array = [_cell(5, 5, _building(odd, 5, 5, 100)), _cell(6, 5, _building(odd, 5, 5, 100))]
	var r4: Dictionary = state.source_schematics_create_state(0, 0, 9, 9, false, "sharded", norm, 64, dup)
	proof["schematics_create_counted_dedupe"] = r4.get("schematic", {}).get("tiles", []).size() == 1 and r4.get("schematic", {}).get("tiles", [{}])[0].get("rotation") == -56
	var cons := _building({"name": "construct", "size": 1, "visible": true, "is_core": false}, 5, 5, 600)
	cons["is_construct"] = true
	cons["current"] = odd
	var r5: Dictionary = state.source_schematics_create_state(0, 0, 9, 9, false, "sharded", norm, 64, [_cell(5, 5, cons)])
	var tile5: Dictionary = r5.get("schematic", {}).get("tiles", [{}])[0]
	proof["schematics_create_construct_current_config"] = is_same(tile5.get("block"), odd) and tile5.get("config") == "last" and tile5.get("x") == 1 and tile5.get("y") == 1
	proof["schematics_create_keys"] = r.keys() == ["schematic", "ops", "found", "team", "bounds"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsCreateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
