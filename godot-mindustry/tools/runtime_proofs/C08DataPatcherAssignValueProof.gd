extends Node

const state := preload("res://src/game/SourceDataPatcherState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var meta: Dictionary = {"type": "Float", "element_type": null, "unlockable": false}
	var r0: Dictionary = state.source_data_patcher_assign_value_state("obj", "speed", meta, 1.0, 1.0, null, {"kind": "direct", "value": 2.5}, false, null, null, null, {}, "Block", "Block", false, "trace")
	proof["assign_direct_sets"] = r0.get("ops") == [["setter", 2.5]] and r0.get("warnings") == [] and r0.get("error") == null
	var r1: Dictionary = state.source_data_patcher_assign_value_state("obj", "speed", meta, 1.0, 9.0, null, {"kind": "direct", "value": 2.5}, true, null, null, null, {}, "Block", "Block", false, "trace")
	proof["assign_direct_modify_prev"] = r1.get("ops") == [["modified_field", "obj", "speed", 1.0], ["setter", 2.5]]
	var r2: Dictionary = state.source_data_patcher_assign_value_state("obj", "speed", meta, null, 7.0, null, {"kind": "json", "is_object": false, "has_type": false, "text": "3"}, true, null, 3.0, null, {}, "Block", "Block", false, "trace")
	proof["assign_json_read_sets"] = r2.get("ops") == [["modified_field", "obj", "speed", 7.0], ["listeners_add"], ["setter", 3.0], ["listeners_pop"]]
	var r3: Dictionary = state.source_data_patcher_assign_value_state("obj", "speed", meta, null, 7.0, null, {"kind": "json", "is_object": false, "has_type": false, "text": "x"}, false, null, null, "bad number", {}, "Block", "Block", false, "trace")
	proof["assign_json_read_throw_warns_pops"] = r3.get("ops") == [["listeners_add"], ["listeners_pop"]] and r3.get("warnings") == ["Failed to read value obj.speed = x: (type = Float elementType = null)\nbad number"]
	var r4: Dictionary = state.source_data_patcher_assign_value_state("obj", "item", {"type": "Item", "element_type": null, "unlockable": true}, null, null, null, {"kind": "json", "is_object": true, "has_type": false, "text": "{name: x}"}, false, null, null, null, {}, "Block", "Block", false, "trace")
	proof["assign_unlockable_new_content_warns"] = r4.get("returned_early") == true and r4.get("ops") == [] and r4.get("warnings") == ["New content must not be instantiated: {name: x}"]
	var r5: Dictionary = state.source_data_patcher_assign_value_state("obj", "cfg", {"type": "Seq", "element_type": "Float", "unlockable": false}, "prevtok", "prevtok", null, {"kind": "json", "is_object": true, "has_type": false, "text": "{}", "children": [{"name": "a"}, {"name": null}, {"name": "b"}]}, false, null, null, null, {"a": {"type": "Int", "element_type": null, "key_type": null}}, "Cfg", "Cfg", false, "trace")
	proof["assign_manual_children_metadata"] = r5.get("ops")[0] == ["get_fields", "Cfg"] and r5.get("ops")[1] == ["assign", "prevtok", "a", {"type": "Float", "element_type": null, "key_type": null}, "obj", "cfg"]
	proof["assign_manual_skips_null_name"] = r5.get("ops").size() == 3 and r5.get("ops")[2][2] == "b"
	var r6: Dictionary = state.source_data_patcher_assign_value_state("obj", "speed", meta, null, null, {"error": "getter boom"}, {"kind": "direct", "value": 1}, false, null, null, null, {}, "Block", "Block", false, "trace")
	proof["assign_getter_throw_propagates"] = r6.get("error") == {"error": "getter boom"} and r6.get("ops") == [] and r6.get("warnings") == []
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataPatcherAssignValueProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
