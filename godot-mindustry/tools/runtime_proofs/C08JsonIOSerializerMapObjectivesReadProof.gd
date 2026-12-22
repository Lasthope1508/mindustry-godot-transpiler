extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var values: Array = [
		{"has_class": true, "class_string": "DestroyBlocksObjective", "read_result": "objA", "has_editor_pos": true, "editor_pos": 65538, "parents_present": true, "parents": []},
		{"has_class": false, "class_string": null, "read_result": "objB", "has_editor_pos": true, "editor_pos": -1, "parents_present": true, "parents": [0, 0, -1, 2, 99]},
	]
	var r: Dictionary = state.source_json_io_serializer_map_objectives_read_state(true, values, null)
	proof["two_iteration_parents"] = r.get("result").get("objectives")[1].get("parents") == [0, 0] and r.get("ops")[0] == ["new_map_objectives"] and r.get("ops").back() == ["parents_add", 1, 0]
	var lower: Dictionary = state.source_json_io_serializer_map_objectives_read_state(true, [values[0], {"has_class": true, "class_string": "destroyBlocks", "read_result": "objC", "has_editor_pos": false, "editor_pos": 0, "parents_present": true, "parents": []}], null)
	proof["lowercase_tag_early_return"] = lower.get("early_return") == true and lower.get("result").get("objectives") == [] and lower.get("completed") == true
	proof["editor_pos_unpack"] = r.get("result").get("objectives")[0].get("editor_x") == 1 and r.get("result").get("objectives")[0].get("editor_y") == 2 and r.get("result").get("objectives")[1].get("editor_x") == -1 and r.get("result").get("objectives")[1].get("editor_y") == -1
	proof["parent_bounds_filter"] = r.get("result").get("objectives")[0].get("parents") == [] and r.get("result").get("objectives")[1].get("parents").size() == 2
	var n: Dictionary = state.source_json_io_serializer_map_objectives_read_state(false, values, null)
	proof["null_data_throws"] = n.get("error") == "NullPointerException" and n.get("completed") == false and n.get("ops") == [["new_map_objectives"]] and n.get("result") == null
	var missing: Dictionary = state.source_json_io_serializer_map_objectives_read_state(true, [{"has_class": false, "class_string": null, "read_result": "objA", "has_editor_pos": false, "editor_pos": 0, "parents_present": false, "parents": []}], null)
	proof["missing_parents_throws"] = missing.get("error") == "NullPointerException" and missing.get("completed") == false and missing.get("ops").back() == ["validate", "objA"]
	var null_obj: Dictionary = state.source_json_io_serializer_map_objectives_read_state(true, [{"has_class": false, "class_string": null, "read_result": null, "has_editor_pos": false, "editor_pos": 0, "parents_present": true, "parents": []}], null)
	proof["null_object_validate_throws"] = null_obj.get("error") == "NullPointerException" and null_obj.get("completed") == false and null_obj.get("ops").back() == ["all_add", null]
	proof["completed_true"] = r.get("completed") == true and r.get("error") == "" and r.get("early_return") == false
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOSerializerMapObjectivesReadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
