extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.Context.resize(int, int) (N2737, core/src/mindustry/core/World.java)
	var tiles_desc: Dictionary = {"width": 2, "height": 2, "tiles": [null, null, null, null]}
	var r: Dictionary = state.source_world_context_resize_state(3, 1, tiles_desc)
	var sibling: Dictionary = state.source_world_resize_state(3, 1, tiles_desc)
	proof["world_context_resize_delegate"] = r.get("delegate") == "world_resize"
	proof["world_context_resize_matches_sibling"] = r.get("result") == sibling
	proof["world_context_resize_resized"] = r.get("result").get("resized") == true
	proof["world_context_resize_same_dims"] = state.source_world_context_resize_state(2, 2, tiles_desc).get("result").get("resized") == false
	proof["world_context_resize_shape"] = r.keys() == ["delegate", "result"]
	proof["world_context_resize_negative_throws"] = state.source_world_context_resize_state(-1, 2, tiles_desc).get("result").get("throws") == true
	proof["world_context_resize_grid_size"] = r.get("result").get("tiles").get("tiles").size() == 3
	proof["world_context_resize_removed"] = r.get("result").get("removed_builds") == []

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldContextResizeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
