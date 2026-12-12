extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- GenerateFilter.GenerateInput.set(Tile) (N2719): core/src/mindustry/maps/filters/GenerateFilter.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var base: Dictionary = {"x": 0, "y": 0, "width": 10, "height": 8, "floor": "old-floor", "block": "old-block", "overlay": "old-overlay", "packed_data": 0, "buffer": [1, 2, 3]}
	var tile: Dictionary = {"x": 5, "y": 6, "block": "stone-wall", "floor": "sand", "overlay": "ore-lead", "packed_data": 42}
	var r: Dictionary = state.source_generate_input_set_tile_state(base, tile).get("state")
	var direct: Dictionary = state.source_generate_input_set_state(base, 5, 6, "stone-wall", "sand", "ore-lead", 42).get("state")
	var same: bool = true
	for key in direct.keys():
		if r.get(key) != direct.get(key):
			same = false
	proof["delegates_same_as_set"] = same and r.size() == direct.size()
	proof["xy_from_tile"] = r.get("x") == 5 and r.get("y") == 6
	proof["block_floor_order"] = r.get("block") == "stone-wall" and r.get("floor") == "sand"
	proof["overlay_packed_from_tile"] = r.get("overlay") == "ore-lead" and r.get("packed_data") == 42
	proof["width_height_preserved"] = r.get("width") == 10 and r.get("height") == 8
	proof["buffer_preserved"] = r.get("buffer") == [1, 2, 3]
	var null_tile: Dictionary = {"x": 1, "y": 2, "block": "air", "floor": "grass", "overlay": null, "packed_data": 7}
	var nulls: Dictionary = state.source_generate_input_set_tile_state(base, null_tile).get("state")
	proof["null_overlay_from_tile"] = nulls.get("overlay") == null and nulls.get("block") == "air"
	proof["input_not_mutated"] = base.get("x") == 0 and tile.get("x") == 5

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GenerateInputSetTileProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
