extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var header: Array = [109, 115, 99, 104]
	var bad: Dictionary = state.source_schematics_read_stream_state([109, 115, 120, 104], 1, true, 2, 2, [], null, false, [], 0, [])
	proof["schematics_read_stream_header_throw"] = bad.get("throws") == true and bad.get("message") == "Not a schematic file (missing header)."
	var ver: Dictionary = state.source_schematics_read_stream_state(header, 7, true, 2, 2, [], null, false, [], 0, [])
	proof["schematics_read_stream_version_throw"] = ver.get("throws") == true and ver.get("message") == "Unknown version: 7 (are you trying to load a schematic from a newer version of the game?)"
	var big: Dictionary = state.source_schematics_read_stream_state(header, 1, true, 129, 2, [], null, false, [], 0, [])
	var many: Dictionary = state.source_schematics_read_stream_state(header, 1, true, 2, 2, [], null, false, [], 16385, [])
	proof["schematics_read_stream_size_limit"] = big.get("message") == "Invalid schematic: Too large (max possible size is 128x128)" and many.get("message") == "Invalid schematic: Too many blocks."
	var blocks: Array = [
		{"name": "duo", "resolved": "duo", "is_legacy": false},
		{"name": "gone", "resolved": null, "is_legacy": false},
		{"name": "old", "resolved": "old", "is_legacy": true},
	]
	var tiles: Array = [
		{"block_index": 0, "position": 65538, "config": "c0", "map_config": "m0", "rotation": 200},
		{"block_index": 1, "position": 0, "config": "c1", "map_config": "m1", "rotation": 0},
		{"block_index": 2, "position": 0, "config": "c2", "map_config": "m2", "rotation": 0},
		{"block_index": 9, "position": -65535, "config": "c9", "map_config": "m9", "rotation": 1},
	]
	var r: Dictionary = state.source_schematics_read_stream_state(header, 1, true, 4, 3, [["name", "s"]], ["a", "b"], false, blocks, 4, tiles)
	var out_tiles: Array = r.get("schematic", {}).get("tiles", [])
	proof["schematics_read_stream_air_fallback_skip"] = out_tiles.size() == 2 and out_tiles[0].get("block") == "duo" and out_tiles[0].get("x") == 1 and out_tiles[0].get("y") == 2 and out_tiles[0].get("rotation") == -56 and out_tiles[1].get("block") == null and out_tiles[1].get("x") == -1 and out_tiles[1].get("y") == 1
	var lab: Dictionary = state.source_schematics_read_stream_state(header, 1, true, 4, 3, [["labels", "junk"]], ["x"], true, blocks, 0, [])
	proof["schematics_read_stream_labels_ignored"] = lab.get("throws") == false and lab.get("schematic", {}).get("labels") == null and r.get("schematic", {}).get("labels") == ["a", "b"]
	var cm: Dictionary = state.source_schematics_read_stream_state(header, 1, true, 4, 3, [["contentMap", "{}"]], null, false, blocks, 0, [])
	proof["schematics_read_stream_content_map_mapper"] = cm.get("mapper_present") == true and r.get("mapper_present") == false
	var v0: Dictionary = state.source_schematics_read_stream_state(header, 0, true, 4, 3, [], null, false, blocks, 1, [tiles[0]])
	proof["schematics_read_stream_ver0_map_config"] = v0.get("schematic", {}).get("tiles", [{}])[0].get("config") == "m0" and out_tiles[0].get("config") == "c0"
	proof["schematics_read_stream_keys"] = r.keys() == ["schematic", "ops", "throws", "message", "version", "mapper_present"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsReadStreamProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
