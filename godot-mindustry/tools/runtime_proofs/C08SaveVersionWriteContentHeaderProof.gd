extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var groups: Array = [
		{"size": 2, "first_mappable": true, "type_ordinal": 1, "names": ["conveyor", "wall"]},
		{"size": 0, "first_mappable": true, "type_ordinal": 0, "names": []},
		{"size": 3, "first_mappable": false, "type_ordinal": 12, "names": ["x", "y", "z"]},
		{"size": 1, "first_mappable": true, "type_ordinal": 200, "names": ["serpulo"]},
	]
	var r: Dictionary = state.source_save_version_write_content_header_state(groups)
	var ops: Array = r.get("ops")
	proof["mappable_count_first"] = ops[0] == ["write_byte", 2] and r.get("mappable") == 2
	proof["empty_skipped"] = not ops.has(["write_byte", 0])
	proof["non_mappable_skipped"] = not ops.has(["write_utf", "x"]) and not ops.has(["write_byte", 12])
	proof["ordinal_short_utf_order"] = ops[1] == ["write_byte", 1] and ops[2] == ["write_short", 2] and ops[3] == ["write_utf", "conveyor"] and ops[4] == ["write_utf", "wall"]
	proof["byte_wrap"] = ops.has(["write_byte", -56])
	var big: Dictionary = state.source_save_version_write_content_header_state([{"size": 40000, "first_mappable": true, "type_ordinal": 0, "names": []}])
	proof["short_wrap"] = big.get("ops").has(["write_short", -25536])
	proof["names_visited_order"] = ops.find(["write_utf", "conveyor"]) < ops.find(["write_utf", "wall"]) and ops.find(["write_utf", "wall"]) < ops.find(["write_utf", "serpulo"]) and r.get("written") == 3
	var zero: Dictionary = state.source_save_version_write_content_header_state([])
	proof["zero_groups"] = zero.get("ops") == [["write_byte", 0]] and zero.get("mappable") == 0 and zero.get("written") == 0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveVersionWriteContentHeaderProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
