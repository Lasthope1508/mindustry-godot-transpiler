extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func tile(floor_id: int, overlay_id: int, block_id: int, save_data: bool, build: Variant) -> Dictionary:
	return {"floor_id": floor_id, "overlay_id": overlay_id, "block_id": block_id, "should_save_data": save_data, "build": build, "data": 1, "floor_data": 2, "overlay_data": 3, "extra_data": 42}


func _ready() -> void:
	var proof: Dictionary = {}

	var tiles: Array = [tile(1, 0, 5, false, null), tile(1, 0, 5, false, null), tile(2, 0, 6, true, {"version": 3, "is_center": true}), tile(2, 0, 6, false, {"version": 3, "is_center": false})]
	var r: Dictionary = state.source_save_version_write_map_state(2, 2, tiles)
	var ops: Array = r.get("ops")
	proof["size_shorts_first"] = ops[0] == ["write_short", 2] and ops[1] == ["write_short", 2]
	proof["floor_overlay_rle"] = ops[2] == ["write_short", 1] and ops[4] == ["write_byte", 1] and ops[5] == ["write_short", 2] and ops[7] == ["write_byte", 1]
	proof["block_rle"] = ops.has(["write_byte", 1]) and ops[8] == ["write_short", 5]
	proof["packed_bits"] = ops.has(["write_byte", 5]) and ops.has(["write_byte", 1])
	proof["savedata_bytes"] = ops.has(["write_int", 42])
	proof["center_chunk"] = ops.has(["write_boolean", true]) and ops.has(["write_chunk", 3])
	proof["noncenter_boolean"] = ops.has(["write_boolean", false])
	var big: Array = []
	for i in range(300):
		big.append(tile(1, 0, 0, false, null))
	var big_ops: Array = state.source_save_version_write_map_state(300, 1, big).get("ops")
	proof["consecutive_cap_255"] = big_ops[4] == ["write_byte", -1] and big_ops[5] == ["write_short", 1]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveVersionWriteMapProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
