extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _tile(block: String, synthetic: bool, packed: int) -> Dictionary:
	return {"block": block, "block_synthetic": synthetic, "floor": "stone", "overlay": "pebbles", "packed_data": packed}


func _result(block_id: int, floor_id: int, overlay_id: int, packed: int) -> Dictionary:
	return {"block_id": block_id, "floor_id": floor_id, "overlay_id": overlay_id, "packed_data": packed, "block": "wall", "block_synthetic": false, "floor": "sand", "floor_is_floor": true, "floor_has_surface": false, "overlay": "ore-copper", "overlay_needs_surface": true, "overlay_is_ore": true}


func _ready() -> void:
	var proof: Dictionary = {}

	var content: Dictionary = {
		5: {"name": "wall", "is_floor": false, "has_surface": false, "needs_surface": false, "is_ore": false, "synthetic": false},
		7: {"name": "sand", "is_floor": true, "has_surface": false, "needs_surface": false, "is_ore": false, "synthetic": false},
		9: {"name": "ore-copper", "is_floor": true, "has_surface": true, "needs_surface": true, "is_ore": true, "synthetic": false},
		-1: {"name": "wrapped", "is_floor": false, "has_surface": false, "needs_surface": false, "is_ore": false, "synthetic": true},
	}
	var tiles: Array = [_tile("air", false, 111), _tile("core", true, 222)]
	var results: Array = [_result(5, 7, 9, 999), _result(5, 7, 9, 888)]
	var buffered: Dictionary = state.source_generate_filter_apply_tiles_state(true, 2, 1, tiles, results, content, "air")
	var bt: Array = buffered.get("tiles")
	proof["apply_tiles_buffered_pack"] = buffered.get("buffer") == [5 + (7 << 16) + (9 << 32), 5 + (7 << 16) + (9 << 32)]
	proof["apply_tiles_buffered_air_overlay"] = bt[0].get("floor") == "sand" and bt[0].get("overlay") == "air"
	proof["apply_tiles_buffered_block_set"] = bt[0].get("block") == "wall"
	proof["apply_tiles_buffered_synthetic_guard"] = bt[1].get("block") == "core" and bt[1].get("floor") == "sand"
	proof["apply_tiles_buffered_packed_kept"] = bt[0].get("packed_data") == 111 and bt[1].get("packed_data") == 222

	var wrap: Dictionary = state.source_generate_filter_apply_tiles_state(true, 1, 1, [_tile("air", false, 1)], [_result(65535, 7, 9, 2)], content, "air")
	proof["apply_tiles_buffered_short_wrap"] = wrap.get("buffer") == [65535 + (7 << 16) + (9 << 32)] and wrap.get("tiles")[0].get("block") == "air"

	var unbuffered: Dictionary = state.source_generate_filter_apply_tiles_state(false, 2, 1, tiles, results, content, "air")
	var ut: Array = unbuffered.get("tiles")
	proof["apply_tiles_unbuffered_packed_set"] = ut[0].get("packed_data") == 999 and ut[1].get("packed_data") == 888 and unbuffered.get("buffer") == []
	proof["apply_tiles_unbuffered_floor_block"] = ut[0].get("floor") == "sand" and ut[0].get("overlay") == "air" and ut[0].get("block") == "wall" and ut[1].get("block") == "core"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GenerateFilterApplyTilesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
