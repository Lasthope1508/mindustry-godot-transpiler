extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var floor_runs: Array = [{"floor_id": 0, "ore_id": 4, "consecutives": 1}]
	var block_entries: Array = [
		{"block_id": 7, "block_name": "wall", "build_present": false, "is_center": true, "build_block_id": -1, "has_building": true, "version": 2, "health": 300, "packed_rot": 0x35, "items_present": true, "power_present": true, "liquids_present": true, "consecutives": 0},
		{"block_id": 0, "block_is_null": true, "block_name": "air", "build_present": false, "is_center": true, "build_block_id": -1, "has_building": false, "consecutives": 0},
	]
	var r: Dictionary = state.source_legacy_save_version_read_map_state(2, 1, false, 0, 9, floor_runs, block_entries, "", "")
	proof["floor_runs_and_air_stone"] = r.get("creates") == [[0, 0, 9, 4, 0], [1, 0, 9, 4, 0]] and r.get("begun") == true and r.get("ended") == true and r.get("completed") == true and r.get("set_blocks") == [[0, 7], [1, 0]]
	var gen: Dictionary = state.source_legacy_save_version_read_map_state(2, 1, true, 0, 9, floor_runs, block_entries, "", "")
	proof["generating_skips_begin_end"] = gen.get("begun") == false and gen.get("ended") == false and not gen.get("ops").has(["begin"]) and not gen.get("ops").has(["end"]) and gen.get("completed") == true
	var bt: Dictionary = state.source_legacy_save_version_read_map_state(2, 1, false, 0, 9, floor_runs, block_entries, "begin", "IOException")
	var rz: Dictionary = state.source_legacy_save_version_read_map_state(2, 1, false, 0, 9, floor_runs, block_entries, "resize", "IOException")
	proof["begin_throw_no_end_resize_throw_end"] = bt.get("completed") == false and bt.get("ended") == false and bt.get("ops")[-1] == ["begin"] and rz.get("completed") == false and rz.get("ended") == true and rz.get("ops")[-1] == ["end"]
	var occ: Dictionary = state.source_legacy_save_version_read_map_state(2, 1, false, 0, 9, floor_runs, [
		{"block_id": 7, "block_name": "wall", "build_present": true, "is_center": false, "build_block_id": 7, "has_building": false, "consecutives": 0},
		{"block_id": 5, "block_name": "rock", "build_present": true, "is_center": false, "build_block_id": 7, "has_building": false, "consecutives": 0},
	], "", "")
	proof["occupied_multiblock_no_override"] = occ.get("ops").has(["occupied", 0, true, true, true]) and occ.get("ops").has(["occupied", 1, false, true, true]) and occ.get("set_blocks") == [[1, 5]] and occ.get("completed") == true
	proof["legacy_chunk_packed_team_rotation"] = r.get("ops").has(["read_byte", "version", 2, "in"]) and r.get("ops").has(["read_unsigned_short", "health", 300, "stream"]) and r.get("ops").has(["set_team", 0, 3]) and r.get("ops").has(["build_rotation", 0, 5]) and r.get("ops").has(["items_read", 0, true]) and r.get("ops").has(["power_read", 0, true]) and r.get("ops").has(["liquids_read", 0, true]) and r.get("ops").has(["read_byte", "skip_cons_valid", "stream"]) and r.get("ops").has(["build_read", 0, 2]) and r.get("ops").find(["build_read", 0, 2]) < r.get("ops").find(["on_read_building"])
	var extra: Dictionary = state.source_legacy_save_version_read_map_state(1, 1, false, 0, 9, [{"floor_id": 3, "ore_id": 0, "consecutives": 0}], [
		{"block_id": 7, "block_name": "wall", "build_present": false, "is_center": true, "build_block_id": -1, "has_building": true, "version": 1, "health": 10, "packed_rot": 0x82 - 256, "team_byte": -2, "items_present": false, "power_present": false, "liquids_present": false, "consecutives": 0},
	], "", "")
	proof["legacy_chunk_team_extra_byte"] = extra.get("ops").has(["read_byte", "team", -2, "stream"]) and extra.get("ops").has(["set_team", 0, -2]) and extra.get("ops").has(["build_rotation", 0, 2]) and not str(extra.get("ops")).contains("items_read") and extra.get("completed") == true
	var ct: Dictionary = state.source_legacy_save_version_read_map_state(2, 1, false, 0, 9, floor_runs, block_entries, "build_read_0", "IOException")
	proof["chunk_throw_wrapped_end_called"] = ct.get("completed") == false and ct.get("error") == "Failed to read tile entity of block: wall" and ct.get("ended") == true and not ct.get("ops").has(["on_read_building"])
	var runs: Dictionary = state.source_legacy_save_version_read_map_state(3, 1, false, 0, 9, [{"floor_id": 3, "ore_id": 0, "consecutives": 2}], [
		{"block_id": 5, "block_name": "rock", "build_present": false, "is_center": true, "build_block_id": -1, "has_building": false, "consecutives": 1},
		{"block_id": 0, "block_is_null": true, "block_name": "air", "build_present": false, "is_center": true, "build_block_id": -1, "has_building": false, "consecutives": 5},
	], "", "")
	proof["null_block_and_consecutive_runs"] = runs.get("set_blocks") == [[0, 5], [1, 5], [2, 0]] and runs.get("completed") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LegacySaveVersionReadMapProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
