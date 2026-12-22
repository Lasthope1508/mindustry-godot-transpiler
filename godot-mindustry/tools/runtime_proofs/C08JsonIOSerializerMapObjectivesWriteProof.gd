extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var objectives: Array = [
		{"present": true, "id": "a", "class_label": "DestroyBlocksObjective", "anonymous": false, "superclass_label": "MapObjective", "fields": {"amount": 3}, "parent_ids": [], "editor_x": 1, "editor_y": 2},
		{"present": true, "id": "b", "class_label": "AnonObjective", "anonymous": true, "superclass_label": "TimerObjective", "fields": {"duration": 60}, "parent_ids": ["a", "missing", "b"], "editor_x": -1, "editor_y": 32767},
	]
	var r: Dictionary = state.source_json_io_serializer_map_objectives_write_state(true, objectives, null)
	proof["array_frame_order"] = r.get("ops")[0] == ["write_array_start"] and r.get("ops")[1] == ["write_object_start", "DestroyBlocksObjective", null] and r.get("ops")[2] == ["write_fields", {"amount": 3}] and r.get("ops")[3] == ["write_array_start", "parents"] and r.get("ops").back() == ["write_array_end"]
	proof["anonymous_superclass"] = r.get("written")[1].get("class_label") == "TimerObjective" and r.get("written")[0].get("class_label") == "DestroyBlocksObjective"
	proof["parents_index_of"] = r.get("written")[1].get("parents") == [0, -1, 1] and r.get("written")[0].get("parents") == []
	proof["editor_pos_pack"] = r.get("written")[0].get("editor_pos") == 65538 and r.get("written")[1].get("editor_pos") == -32769
	var n: Dictionary = state.source_json_io_serializer_map_objectives_write_state(false, objectives, null)
	proof["null_exec_throws"] = n.get("error") == "NullPointerException" and n.get("completed") == false and n.get("ops") == [["write_array_start"]] and n.get("written") == null
	var p: Dictionary = state.source_json_io_serializer_map_objectives_write_state(true, [objectives[0], {"present": false, "id": "x"}], null)
	proof["null_object_partial"] = p.get("error") == "NullPointerException" and p.get("completed") == false and p.get("written").size() == 1 and p.get("ops").back() == ["write_object_end"]
	var e: Dictionary = state.source_json_io_serializer_map_objectives_write_state(true, [], null)
	proof["empty_exec"] = e.get("ops") == [["write_array_start"], ["write_array_end"]] and e.get("written") == [] and e.get("completed") == true
	proof["completed_true"] = r.get("completed") == true and r.get("error") == "" and e.get("error") == ""
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOSerializerMapObjectivesWriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
