extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var grid: Array = [null, null, null, null, null, null]
	var r0: Dictionary = state.source_world_context_create_state(grid, 3, 1, 1, 10, 11, 12)
	proof["cc_stores_at_index"] = r0.get("index") == 4 and r0.get("tiles")[4] == r0.get("tile") and r0.get("throws") == false
	proof["cc_tile_fields"] = r0.get("tile") == {"x": 1, "y": 1, "floor_id": 10, "overlay_id": 11, "wall_id": 12}
	var r1: Dictionary = state.source_world_context_create_state(grid, 3, 40000, 0, 1, 2, 3)
	proof["cc_short_wrap_xy"] = r1.get("tile").get("x") == -25536 and r1.get("throws") == true
	var r2: Dictionary = state.source_world_context_create_state(grid, 3, 3, 0, 1, 2, 3)
	proof["cc_x_overflow_next_row"] = r2.get("index") == 3 and r2.get("throws") == false and r2.get("tiles")[3] == r2.get("tile")
	var r3: Dictionary = state.source_world_context_create_state(grid, 3, 0, 2, 1, 2, 3)
	proof["cc_oob_throws_not_stored"] = r3.get("throws") == true and r3.get("tiles") == grid
	var r4: Dictionary = state.source_world_context_create_state(grid, 3, -1, 0, 1, 2, 3)
	proof["cc_negative_index_throws"] = r4.get("throws") == true and r4.get("index") == -1
	proof["cc_input_not_mutated"] = grid == [null, null, null, null, null, null]
	proof["cc_return_same_tile"] = is_same(r0.get("tiles")[4], r0.get("tile"))
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldContextCreateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
