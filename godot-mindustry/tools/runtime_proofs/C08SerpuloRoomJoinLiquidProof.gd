extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var cells: Dictionary = {}
	for cx in range(5, 16):
		for cy in range(5, 16):
			cells["%d,%d" % [cx, cy]] = {"floor": "sand", "is_liquid": false}
	var r: Dictionary = state.source_serpulo_room_join_liquid_state(10, 10, 30, 30, 100.0, 2, [{"x": 10, "y": 10}], 100, 100, cells)
	proof["join_liquid_nscl_avoid"] = r.get("nscl") == 600.0 and r.get("avoid") == 4 and r.get("heuristic").get("solid_or_dry_cost") == 70.0
	var near: Dictionary = state.source_serpulo_room_join_liquid_state(30, 30, 30, 30, 100.0, 2, [{"x": 30, "y": 30}], 100, 100, cells)
	proof["join_liquid_skip_near_core"] = near.get("skipped") == 1 and near.get("ops").size() == 3
	var boundary: Dictionary = state.source_serpulo_room_join_liquid_state(34, 30, 30, 30, 100.0, 2, [{"x": 34, "y": 30}], 100, 100, cells)
	proof["join_liquid_skip_boundary"] = boundary.get("skipped") == 1
	var air_count: int = 0
	var floor_ops: Array = []
	for op in r.get("ops"):
		if op[0] == "set_block":
			air_count += 1
		if op[0] == "set_floor":
			floor_ops.append(op)
	proof["join_liquid_air_circle"] = air_count == 9
	proof["join_liquid_floor_center_only"] = floor_ops.size() == 1 and floor_ops[0][1] == 10 and floor_ops[0][2] == 10
	proof["join_liquid_sand_water"] = floor_ops[0][3] == "sand-water"
	cells["10,10"] = {"floor": "stone", "is_liquid": false}
	var tainted: Dictionary = state.source_serpulo_room_join_liquid_state(10, 10, 30, 30, 100.0, 2, [{"x": 10, "y": 10}], 100, 100, cells)
	proof["join_liquid_tainted"] = tainted.get("ops").has(["set_floor", 10, 10, "darksand-tainted-water"])
	cells["10,10"] = {"floor": "water", "is_liquid": true}
	var liquid: Dictionary = state.source_serpulo_room_join_liquid_state(10, 10, 30, 30, 100.0, 2, [{"x": 10, "y": 10}], 100, 100, cells)
	var liquid_floor_sets: int = 0
	for op in liquid.get("ops"):
		if op[0] == "set_floor":
			liquid_floor_sets += 1
	proof["join_liquid_liquid_floor_no_set"] = liquid_floor_sets == 0 and liquid.get("ops").has(["set_block", 10, 10, "air"])
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SerpuloRoomJoinLiquidProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
