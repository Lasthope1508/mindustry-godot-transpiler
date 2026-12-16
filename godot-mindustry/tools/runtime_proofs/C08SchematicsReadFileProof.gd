extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var file := {"name": "my-schem.msch"}
	var unnamed := {"tags": {"description": "d"}}
	var r: Dictionary = state.source_schematics_read_file_state(file, unnamed, "my-schem", false, "")
	proof["schematics_read_file_ops_buffer"] = r.get("ops") == [["file_read", file, 1024], ["read_stream"]]
	proof["schematics_read_file_name_filled"] = r.get("name_set") == true and unnamed.get("tags", {}).get("name") == "my-schem"
	var named := {"tags": {"name": "kept"}}
	var r2: Dictionary = state.source_schematics_read_file_state(file, named, "other", false, "")
	proof["schematics_read_file_name_not_overwritten"] = r2.get("name_set") == false and named.get("tags", {}).get("name") == "kept"
	proof["schematics_read_file_name_not_evaluated"] = r2.get("name_evaluated") == false and r.get("name_evaluated") == true
	proof["schematics_read_file_file_set"] = r.get("file_set") == true and is_same(unnamed.get("file"), file)
	proof["schematics_read_file_identity"] = is_same(r.get("schematic"), unnamed)
	var untouched := {"tags": {}}
	var r3: Dictionary = state.source_schematics_read_file_state(file, untouched, "x", true, "bad header")
	proof["schematics_read_file_throw_no_mutation"] = r3.get("throws") == true and r3.get("message") == "bad header" and untouched.get("tags", {}).is_empty() and not untouched.has("file") and r3.get("file_set") == false
	proof["schematics_read_file_keys"] = r.keys() == ["schematic", "ops", "throws", "message", "name_set", "name_evaluated", "file_set"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsReadFileProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
