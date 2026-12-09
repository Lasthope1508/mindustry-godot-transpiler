extends Node

const world_state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.getQuadBounds(Rect) (N2627):
	# World.getQuadBounds(Rect) (World.java:240-242):
	#     public Rect getQuadBounds(Rect in){
	#         return in.set(-finalWorldBounds, -finalWorldBounds, width() * tilesize + finalWorldBounds * 2, height() * tilesize + finalWorldBounds * 2);
	#     }
	# TRAP (floats, not ints): the bounds are floats -- width *
	# tilesize is int arithmetic, but adding the float margin makes
	# every slot a float.

	# A zero margin gives the plain tile rectangle.
	proof["quad_bounds_zero_bounds"] = world_state.source_world_get_quad_bounds_state(10, 20, 8, 0.0).get("quad_bounds") == [0.0, 0.0, 80.0, 160.0]

	# A margin offsets the origin negatively and grows both extents.
	proof["quad_bounds_negative_offset"] = world_state.source_world_get_quad_bounds_state(10, 20, 8, 16.0).get("quad_bounds") == [-16.0, -16.0, 112.0, 192.0]

	# The bounds carry exactly four values.
	var result: Dictionary = world_state.source_world_get_quad_bounds_state(10, 20, 8, 16.0)
	proof["quad_bounds_four_values"] = (result.get("quad_bounds") as Array).size() == 4

	# Every slot is a real float, not an int.
	var bounds: Array = result.get("quad_bounds")
	proof["quad_bounds_all_floats"] = typeof(bounds[0]) == TYPE_FLOAT and typeof(bounds[1]) == TYPE_FLOAT and typeof(bounds[2]) == TYPE_FLOAT and typeof(bounds[3]) == TYPE_FLOAT

	# The tilesize scales the tile counts into pixels.
	proof["quad_bounds_tilesize_scales"] = world_state.source_world_get_quad_bounds_state(5, 5, 32, 0.0).get("quad_bounds") == [0.0, 0.0, 160.0, 160.0]

	# The function reads no state, so repeated calls agree exactly.
	var again: Dictionary = world_state.source_world_get_quad_bounds_state(10, 20, 8, 16.0)
	proof["quad_bounds_deterministic"] = again == result

	# Each call returns a fresh Array -- mutating one never touches
	# the next call's result.
	var first: Array = world_state.source_world_get_quad_bounds_state(10, 20, 8, 16.0).get("quad_bounds")
	first[0] = 999.0
	var second: Array = world_state.source_world_get_quad_bounds_state(10, 20, 8, 16.0).get("quad_bounds")
	proof["quad_bounds_fresh_array"] = second[0] == -16.0

	# The result carries exactly the one envelope key.
	proof["quad_bounds_result_has_key"] = result.size() == 1 and result.has("quad_bounds")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldGetQuadBoundsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
