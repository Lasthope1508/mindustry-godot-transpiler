extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var floor_runs: Array = [{"floor_id": 0, "ore_id": 4, "consecutives": 1}]
	var block_entries: Array = [
		{"block_id": 7, "block_name": "wall", "packed_check": 1, "is_center": true, "build_present": true, "has_building": true, "revision": 2, "consecutives": 0},
		{"block_id": 0, "block_is_null": true, "block_name": "air", "packed_check": 0, "build_present": false, "has_building": false, "consecutives": 0},
	]
	var r: Dictionary = state.source_short_chunk_save_version_read_map_state(2, 1, false, 0, 9, floor_runs, block_entries, "", "")
	proof["floor_runs_and_air_stone"] = r.get("creates") == [[0, 0, 9, 4, 0], [1, 0, 9, 4, 0]] and r.get("begun") == true and r.get("ended") == true and r.get("completed") == true and r.get("set_blocks") == [[0, 7], [1, 0]]
	var gen: Dictionary = state.source_short_chunk_save_version_read_map_state(2, 1, true, 0, 9, floor_runs, block_entries, "", "")
	proof["generating_skips_begin_end"] = gen.get("begun") == false and gen.get("ended") == false and not gen.get("ops").has(["begin"]) and not gen.get("ops").has(["end"]) and gen.get("completed") == true
	var bt: Dictionary = state.source_short_chunk_save_version_read_map_state(2, 1, false, 0, 9, floor_runs, block_entries, "begin", "IOException")
	var rz: Dictionary = state.source_short_chunk_save_version_read_map_state(2, 1, false, 0, 9, floor_runs, block_entries, "resize", "IOException")
	proof["begin_throw_no_end_resize_throw_end"] = bt.get("completed") == false and bt.get("ended") == false and bt.get("ops")[-1] == ["begin"] and rz.get("completed") == false and rz.get("ended") == true and rz.get("ops")[-1] == ["end"]
	var nd: Dictionary = state.source_short_chunk_save_version_read_map_state(1, 1, false, 0, 9, [{"floor_id": 3, "ore_id": 0, "consecutives": 0}], [
		{"block_id": 7, "block_name": "wall", "packed_check": 4, "data": -3, "floor_data": 5, "overlay_data": 6, "extra_data": 70000, "build_present": true, "has_building": false, "consecutives": 9},
	], "", "")
	proof["new_data_assign_after_set_block"] = nd.get("ops").has(["packed_check", 0, false, false, true]) and nd.get("ops").find(["set_block", 0, 7]) < nd.get("ops").find(["tile_data", 0, -3, 5, 6, 70000]) and nd.get("ops").has(["on_read_tile_data"]) and not str(nd.get("ops")).contains("old_tile_data") and nd.get("set_blocks") == [[0, 7]] and nd.get("completed") == true
	var od: Dictionary = state.source_short_chunk_save_version_read_map_state(1, 1, false, 0, 9, [{"floor_id": 3, "ore_id": 0, "consecutives": 0}], [
		{"block_id": 7, "block_name": "wall", "packed_check": 2, "old_data": -9, "build_present": false, "has_building": false, "consecutives": 9},
	], "", "")
	proof["old_data_second_set_block"] = od.get("ops").has(["packed_check", 0, false, true, false]) and od.get("set_blocks") == [[0, 7], [0, 7]] and od.get("ops").has(["read_byte", "old_data", -9]) and od.get("ops").has(["old_tile_data", 0, -9]) and od.get("completed") == true
	proof["entity_center_legacy_chunk"] = r.get("ops").has(["packed_check", 0, true, false, false]) and r.get("ops").has(["read_boolean", "is_center", true]) and r.get("ops").has(["build_enabled", 0, true]) and r.get("ops").has(["read_legacy_short_chunk", 0]) and r.get("ops").has(["read_byte", "revision", 2, "in"]) and r.get("ops").has(["read_all", 0, 2]) and r.get("ops").find(["read_all", 0, 2]) < r.get("ops").find(["on_read_building"])
	var sk: Dictionary = state.source_short_chunk_save_version_read_map_state(2, 1, false, 0, 9, floor_runs, [
		{"block_id": 7, "block_name": "wall", "packed_check": 1, "is_center": true, "build_present": false, "has_building": false, "consecutives": 0},
		{"block_id": 7, "block_name": "wall", "packed_check": 1, "is_center": false, "build_present": true, "has_building": true, "revision": 1, "consecutives": 0},
	], "", "")
	var ct: Dictionary = state.source_short_chunk_save_version_read_map_state(2, 1, false, 0, 9, floor_runs, block_entries, "read_all_0", "IOException")
	proof["entity_skip_and_throw_wrapped"] = sk.get("ops").has(["skip_legacy_short_chunk", 0]) and sk.get("ops").has(["on_read_building"]) and not sk.get("ops").has(["set_block", 1, 7]) and sk.get("set_blocks") == [[0, 7]] and sk.get("completed") == true and ct.get("completed") == false and ct.get("error") == "Failed to read tile entity of block: wall" and ct.get("ended") == true and not ct.get("ops").has(["on_read_building"])
	var runs: Dictionary = state.source_short_chunk_save_version_read_map_state(3, 1, false, 0, 9, [{"floor_id": 3, "ore_id": 0, "consecutives": 2}], [
		{"block_id": 5, "block_name": "rock", "packed_check": 0, "build_present": false, "has_building": false, "consecutives": 1},
		{"block_id": 0, "block_is_null": true, "block_name": "air", "packed_check": 6, "data": 1, "floor_data": 2, "overlay_data": 3, "extra_data": 4, "old_data": 8, "build_present": false, "has_building": false, "consecutives": 5},
	], "", "")
	proof["null_block_and_consecutive_runs"] = runs.get("set_blocks") == [[0, 5], [1, 5], [2, 0], [2, 0]] and runs.get("ops").has(["packed_check", 2, false, true, true]) and runs.get("ops").has(["tile_data", 2, 1, 2, 3, 4]) and runs.get("ops").has(["old_tile_data", 2, 8]) and runs.get("completed") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ShortChunkSaveVersionReadMapProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
