extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var same: Dictionary = state.source_world_resize_state(2, 2, {"width": 2, "height": 2, "tiles": [{"build": "duo"}, null, null, null]})
	proof["same_dims_kept"] = same.get("resized") == false and same.get("tiles").get("width") == 2 and same.get("tiles").get("tiles") == [{"build": null}, null, null, null]
	var wider: Dictionary = state.source_world_resize_state(3, 2, {"width": 2, "height": 2, "tiles": [null, null, null, null]})
	proof["width_change_resizes"] = wider.get("resized") == true and wider.get("tiles").get("width") == 3 and wider.get("tiles").get("tiles").size() == 6
	var taller: Dictionary = state.source_world_resize_state(2, 3, {"width": 2, "height": 2, "tiles": [null, null, null, null]})
	proof["height_change_resizes"] = taller.get("resized") == true and taller.get("tiles").get("height") == 3
	var cleared: Dictionary = state.source_world_resize_state(3, 3, {"width": 2, "height": 2, "tiles": [{"build": "duo"}, {"build": "hail"}, null, null]})
	proof["buildings_cleared_first"] = cleared.get("removed_builds") == ["duo", "hail"]
	proof["fresh_grid_empty"] = cleared.get("tiles").get("tiles") == [null, null, null, null, null, null, null, null, null]
	proof["removed_reported"] = same.get("removed_builds") == ["duo"]
	var negative: Dictionary = state.source_world_resize_state(-1, 2, {"width": 2, "height": 2, "tiles": [{"build": "duo"}, null, null, null]})
	proof["negative_throws"] = negative.get("throws") == true and negative.get("removed_builds") == ["duo"]
	var input_tiles: Dictionary = {"width": 2, "height": 2, "tiles": [{"build": "duo"}, null, null, null]}
	state.source_world_resize_state(2, 2, input_tiles)
	proof["input_not_mutated"] = input_tiles.get("tiles") == [{"build": "duo"}, null, null, null]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldResizeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
