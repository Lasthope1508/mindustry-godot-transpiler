extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _schem() -> Dictionary:
	return {"width": 4, "height": 3, "tags": [["name", "s"], ["labels", "old"]], "labels_json": "[\"a\"]", "content_map_json": "{\"0\":{\"copper\":0}}", "tiles": [
		{"block": "duo", "x": 1, "y": 2, "config": "copper", "config_mappable": true, "config_type_ordinal": 0, "config_name": "copper", "config_id": 0, "rotation": 200},
		{"block": "wall", "x": -1, "y": 1, "config": null, "config_mappable": false, "config_type_ordinal": 0, "config_name": "", "config_id": 0, "rotation": 1},
		{"block": "duo", "x": 3, "y": 0, "config": "lead", "config_mappable": true, "config_type_ordinal": 0, "config_name": "lead", "config_id": 1, "rotation": 2},
	]}


func _ready() -> void:
	var proof: Dictionary = {}
	var out := {"name": "stream"}
	var r: Dictionary = state.source_schematics_write_stream_state(_schem(), out, false, "")
	var ops: Array = r.get("ops", [])
	proof["schematics_write_stream_header_version"] = ops[0] == ["write_header", [109, 115, 99, 104]] and ops[1] == ["write_version", 1] and ops[2] == ["open_deflater", out]
	proof["schematics_write_stream_tags_mutated"] = r.get("tags") == [["name", "s"], ["labels", "[\"a\"]"], ["contentMap", "{\"0\":{\"copper\":0}}"]]
	proof["schematics_write_stream_content_map"] = r.get("content_map") == {0: {"copper": 0, "lead": 1}}
	proof["schematics_write_stream_blocks_ordered_dedupe"] = r.get("blocks") == ["duo", "wall"]
	proof["schematics_write_stream_pack_signed"] = ops.has(["write_int", 65538]) and ops.has(["write_int", -65535])
	proof["schematics_write_stream_byte_narrow"] = ops.has(["write_byte", -56]) and ops.has(["write_byte", 3]) and ops.has(["write_byte", 2])
	var schem2 := _schem()
	var r2: Dictionary = state.source_schematics_write_stream_state(schem2, out, true, "disk full")
	proof["schematics_write_stream_throw_no_mutation"] = r2.get("throws") == true and r2.get("message") == "disk full" and r2.get("tags") == [["name", "s"], ["labels", "old"]] and r2.get("ops", []).size() == 3
	proof["schematics_write_stream_keys"] = r.keys() == ["ops", "tags", "blocks", "content_map", "throws", "message"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsWriteStreamProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
