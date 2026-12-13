extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.Context.tile(int) (N2737, core/src/mindustry/core/World.java)
	var tile_a: Dictionary = {"x": 0}
	var tile_b: Dictionary = {"x": 1}
	var tiles_desc: Array = [tile_a, null, tile_b]
	var r: Dictionary = state.source_world_context_tile_state(tiles_desc, 2)
	proof["world_context_tile_lookup"] = r.get("tile") == tile_b and r.get("throws") == false
	proof["world_context_tile_identity"] = is_same(r.get("tile"), tile_b)
	proof["world_context_tile_first"] = is_same(state.source_world_context_tile_state(tiles_desc, 0).get("tile"), tile_a)
	proof["world_context_tile_last"] = state.source_world_context_tile_state(tiles_desc, 2).get("throws") == false
	var null_slot: Dictionary = state.source_world_context_tile_state(tiles_desc, 1)
	proof["world_context_tile_null_slot"] = null_slot.get("tile") == null and null_slot.get("throws") == false
	proof["world_context_tile_past_end_throws"] = state.source_world_context_tile_state(tiles_desc, 3).get("throws") == true
	proof["world_context_tile_negative_throws"] = state.source_world_context_tile_state(tiles_desc, -1).get("throws") == true
	proof["world_context_tile_shape"] = r.keys() == ["tile", "throws"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldContextTileProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
