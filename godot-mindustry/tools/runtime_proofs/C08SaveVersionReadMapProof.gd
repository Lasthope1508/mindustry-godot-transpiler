extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var floor_runs: Array = [{"floor_id": 0, "ore_id": 4, "consecutives": 1}]
	var block_entries: Array = [
		{"block_id": 7, "packed_check": 5, "data": 1, "floor_data": 2, "overlay_data": 3, "extra_data": 99, "is_center": true, "build_present": true, "has_building": true, "revision": 2, "block_name": "wall", "consecutives": 0},
		{"block_id": 0, "block_is_null": true, "packed_check": 0, "consecutives": 0},
	]
	var r: Dictionary = state.source_save_version_read_map_state(2, 1, false, 0, 9, floor_runs, block_entries, "", "")
	proof["floor_runs_and_air_stone"] = r.get("creates") == [[0, 0, 9, 4, 0], [1, 0, 9, 4, 0]] and r.get("begun") == true and r.get("ended") == true and r.get("completed") == true
	var gen: Dictionary = state.source_save_version_read_map_state(2, 1, true, 0, 9, floor_runs, block_entries, "", "")
	proof["generating_skips_begin_end"] = gen.get("begun") == false and gen.get("ended") == false and not gen.get("ops").has(["begin"]) and not gen.get("ops").has(["end"]) and gen.get("completed") == true
	var bt: Dictionary = state.source_save_version_read_map_state(2, 1, false, 0, 9, floor_runs, block_entries, "begin", "IOException")
	proof["begin_throw_no_end"] = bt.get("completed") == false and bt.get("ended") == false and bt.get("ops")[-1] == ["begin"] and bt.get("creates").is_empty()
	proof["entity_data_center_path"] = r.get("ops").has(["tile_data", 0, 1, 2, 3, 99]) and r.get("ops").has(["build_enabled", 0, true]) and r.get("ops").has(["read_chunk_reads", 2]) and r.get("ops").has(["read_all", 0, 2]) and r.get("ops").has(["on_read_building"]) and r.get("ops").find(["on_read_tile_data"]) < r.get("ops").find(["on_read_building"])
	proof["null_block_and_consecutives"] = r.get("set_blocks") == [[0, 7], [1, 0]]
	var data_only: Dictionary = state.source_save_version_read_map_state(1, 1, false, 0, 9, [{"floor_id": 3, "ore_id": 0, "consecutives": 0}], [{"block_id": 7, "packed_check": 4, "data": 1, "floor_data": 0, "overlay_data": 0, "extra_data": 5, "consecutives": 5}], "", "")
	var consec_reads: int = 0
	for op in data_only.get("ops"):
		if op[0] == "read_unsigned_byte":
			consec_reads += 1
	proof["data_without_entity_no_consecutives"] = consec_reads == 1 and data_only.get("set_blocks") == [[0, 7]] and data_only.get("completed") == true
	var noncenter: Dictionary = state.source_save_version_read_map_state(1, 1, false, 0, 9, [{"floor_id": 3, "ore_id": 0, "consecutives": 0}], [{"block_id": 7, "packed_check": 1, "is_center": false, "has_building": true, "consecutives": 3}], "", "")
	proof["noncenter_entity_no_chunk_no_consecutives"] = noncenter.get("set_blocks").is_empty() and not str(noncenter.get("ops")).contains("read_chunk_reads") and not str(noncenter.get("ops")).contains("skip_chunk") and not str(noncenter.get("ops")).contains("on_read_building") and noncenter.get("completed") == true
	var rt: Dictionary = state.source_save_version_read_map_state(2, 1, false, 0, 9, floor_runs, block_entries, "read_all_0", "IOException")
	proof["read_all_throw_wrapped_end_called"] = rt.get("completed") == false and rt.get("error") == "Failed to read tile entity of block: wall" and rt.get("ended") == true and not rt.get("ops").has(["on_read_building"])

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveVersionReadMapProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
