extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.floorWorld(float, float) (N2690): core/src/mindustry/core/World.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var floor_a: Dictionary = {"id": "stone"}
	var air_floor: Dictionary = {"id": "air"}
	var tile_a: Dictionary = {"id": "a", "x": 2, "y": 3, "build": null, "floor": floor_a, "build_tile": null}
	var tile_b: Dictionary = {"id": "b", "x": 1, "y": 1, "build": null, "floor": null, "build_tile": null}
	var tiles: Dictionary = {"2,3": tile_a, "1,1": tile_b}
	proof["floor_world_basic"] = state.source_world_floor_world_state(tiles, 10, 10, 2, 3, air_floor).get("floor") == floor_a
	proof["floor_world_identity"] = is_same(state.source_world_floor_world_state(tiles, 10, 10, 2, 3, air_floor).get("floor"), floor_a)
	proof["floor_world_out_of_bounds_air"] = state.source_world_floor_world_state(tiles, 10, 10, 10, 3, air_floor).get("floor") == air_floor
	proof["floor_world_empty_slot_air"] = state.source_world_floor_world_state(tiles, 10, 10, 0, 0, air_floor).get("floor") == air_floor
	proof["floor_world_negative_air"] = state.source_world_floor_world_state(tiles, 10, 10, -1, 3, air_floor).get("floor") == air_floor
	proof["floor_world_null_floor_kept"] = state.source_world_floor_world_state(tiles, 10, 10, 1, 1, air_floor).get("floor") == null
	proof["floor_world_air_identity"] = is_same(state.source_world_floor_world_state(tiles, 10, 10, 10, 3, air_floor).get("floor"), air_floor)
	proof["floor_world_one_key"] = state.source_world_floor_world_state(tiles, 10, 10, 2, 3, air_floor).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldFloorWorldProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
