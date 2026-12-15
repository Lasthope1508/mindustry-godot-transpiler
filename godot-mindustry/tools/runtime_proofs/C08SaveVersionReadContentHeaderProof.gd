extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var entries: Array = [
		{"type_byte": 1, "total": 2, "names": [{"name": "old-wall", "resolved": "wall"}, {"name": "conveyor", "resolved": "conveyor"}]},
		{"type_byte": 0, "total": 1, "names": [{"name": "old-wall", "resolved": "item_old_wall"}]},
	]
	var fallback: Dictionary = {"old-wall": "copper-wall"}
	var r: Dictionary = state.source_save_version_read_content_header_state(10, 2, entries, fallback)
	var ops: Array = r.get("ops")
	proof["mapped_unsigned_first"] = ops[0] == ["read_unsigned_byte", 2] and r.get("mapped") == 2
	proof["block_fallback_applied"] = ops.has(["get_by_name", 1, "copper-wall"]) and ops.has(["get_by_name", 1, "conveyor"])
	proof["non_block_no_fallback"] = ops.has(["get_by_name", 0, "old-wall"]) and not ops.has(["get_by_name", 0, "copper-wall"])
	var map: Array = r.get("map")
	proof["mapper_set"] = ops.has(["set_temporary_mapper", map]) and map.size() == 18 and map[1] == ["wall", "conveyor"] and map[0] == ["item_old_wall"] and map[2] == []
	proof["old_version_fires"] = ops[ops.size() - 2] == ["fire_data_patch_load", []] and ops[ops.size() - 1] == ["data_load", []] and r.get("completed") == true
	var r11: Dictionary = state.source_save_version_read_content_header_state(11, 0, [], {})
	proof["new_version_no_fire"] = r11.get("ops").size() == 2 and r11.get("ops")[1][0] == "set_temporary_mapper" and r11.get("completed") == true
	var bad: Dictionary = state.source_save_version_read_content_header_state(11, 1, [{"type_byte": 18, "total": 0, "names": []}], {})
	proof["bad_type_throws"] = bad.get("thrown") == true and bad.get("error") == "ArrayIndexOutOfBoundsException: Index 18 out of bounds for length 18" and bad.get("completed") == false
	var neg: Dictionary = state.source_save_version_read_content_header_state(11, 1, [{"type_byte": 0, "total": -1, "names": []}], {})
	proof["negative_total_throws"] = neg.get("thrown") == true and neg.get("error") == "NegativeArraySizeException: -1" and neg.get("completed") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveVersionReadContentHeaderProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
