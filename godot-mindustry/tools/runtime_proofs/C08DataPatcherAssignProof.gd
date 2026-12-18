extends Node

const state := preload("res://src/game/SourceDataPatcherState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func call_assign(overrides: Dictionary) -> Dictionary:
	var a: Dictionary = {
		"object_kind": "other", "object_name": "duo", "field": "health",
		"value": {"kind": "json_number", "text": "10", "children": [], "number": 10.0},
		"metadata": null, "parent_object": "parent", "parent_field": "items",
		"visit_stack_size": 3, "nested_steps": [], "length": 2, "other_length": 1,
		"converted_key": "copper", "attribute_key": null, "attribute_prev": 0.5,
		"actual_type_simple_name": "ItemTurret", "actual_is_anonymous": false,
		"superclass_simple_name": "Turret", "fields": {}, "check_field_result": false,
		"headless": false, "implicit_nullable_contains": false,
		"consumes": {"prev_builder": "prev-cons", "had_items": true, "had_liquids": false, "had_power": true, "accepted_items": true, "read_error": null, "block_name": "duo"},
		"resolve_controller_result": "controller-prov", "unit_type_result": "unit-ctor",
	}
	for key in overrides:
		a[key] = overrides[key]
	return state.source_data_patcher_assign_state(a["object_kind"], a["object_name"], a["field"], a["value"], a["metadata"], a["parent_object"], a["parent_field"], a["visit_stack_size"], a["nested_steps"], a["length"], a["other_length"], a["converted_key"], a["attribute_key"], a["attribute_prev"], a["actual_type_simple_name"], a["actual_is_anonymous"], a["superclass_simple_name"], a["fields"], a["check_field_result"], a["headless"], a["implicit_nullable_contains"], a["consumes"], a["resolve_controller_result"], a["unit_type_result"])


func _ready() -> void:
	var proof: Dictionary = {}

	var r0: Dictionary = call_assign({"field": ""})
	var r0b: Dictionary = call_assign({"field": "a.b.c", "nested_steps": [{"resolve_null": false, "object_kind": "other", "object_name": "mid", "metadata": null}, {"resolve_null": true, "object_kind": "other", "object_name": "leaf", "metadata": null}]})
	var r0c: Dictionary = call_assign({"field": "a.health", "nested_steps": [{"resolve_null": false, "object_kind": "other", "object_name": "mid", "metadata": null}], "fields": {"health": {"field_repr": "health-field", "nullable": false, "type_name": "float"}}})
	proof["assign_empty_and_nested"] = r0.get("returned_early") == true and r0.get("visit_truncate_to") == null and r0.get("ops").is_empty() and r0b.get("warnings") == ["Failed to resolve mid.b"] and r0b.get("visit_truncate_to") == 3 and r0b.get("ops").has(["visit", "mid"]) and r0c.get("final_field") == "health" and r0c.get("parent_object") == "duo" and r0c.get("parent_field") == "a"

	var r1: Dictionary = call_assign({"object_kind": "root", "object_name": "root", "field": "duo", "value": {"kind": "json_object", "text": "{}", "children": ["health", "range"], "number": 0.0}})
	var r1b: Dictionary = call_assign({"object_kind": "root", "object_name": "root", "field": "duo"})
	proof["assign_root"] = r1.get("ops").has(["assign_recursive", "root", "duo.health", "health"]) and r1.get("ops").has(["assign_recursive", "root", "duo.range", "range"]) and r1b.get("warnings") == ["Content 'duo' cannot be assigned."]

	var meta: Dictionary = {"type_name": "Seq", "type_is_array": false, "component_type": null, "element_type": "ItemStack", "key_type": null}
	var r2: Dictionary = call_assign({"object_kind": "seq", "field": "+", "metadata": meta, "value": {"kind": "json_array", "text": "[]", "children": [], "number": 0.0}})
	var r2b: Dictionary = call_assign({"object_kind": "array", "field": "+", "metadata": {"type_name": "ItemStack[]", "type_is_array": true, "component_type": "ItemStack", "element_type": null, "key_type": null}})
	proof["assign_seq_array_add"] = r2.get("multi_add") == true and r2.get("meta_used") == meta and r2.get("ops").has(["modified_field", "parent", "items", "seq_copy"]) and r2b.get("multi_add") == false and r2b.get("meta_used").get("type_name") == "ItemStack" and str(r2b.get("ops")).contains("array_append")

	var r3: Dictionary = call_assign({"object_kind": "seq", "field": "x", "metadata": meta})
	var r3b: Dictionary = call_assign({"object_kind": "array", "field": "5", "metadata": meta})
	var r3c: Dictionary = call_assign({"object_kind": "seq", "field": "1", "metadata": meta})
	proof["assign_index_bounds"] = r3.get("warnings") == ["Invalid number for array access: 'x'"] and r3b.get("warnings") == ["Number outside of array bounds: '5' (length is 2)"] and str(r3c.get("ops")).contains("seq_set") and r3c.get("meta_used").get("type_name") == "ItemStack"

	var r4: Dictionary = call_assign({"object_kind": "object_set", "field": "+", "metadata": meta})
	var r4b: Dictionary = call_assign({"object_kind": "object_map", "field": "copper", "metadata": {"type_name": "ObjectMap", "type_is_array": false, "component_type": null, "element_type": "Integer", "key_type": "Item"}, "value": {"kind": "json_string", "text": "-", "children": [], "number": 0.0}})
	var r4c: Dictionary = call_assign({"object_kind": "object_float_map", "field": "copper", "metadata": null})
	proof["assign_set_map_floatmap"] = r4.get("meta_used") == meta and str(r4.get("ops")).contains("set_add") and r4b.get("ops").has(["map_remove", "copper"]) and r4b.get("ops").has(["convert_key", "copper", "Item"]) and r4c.get("warnings") == ["ObjectFloatMap cannot be parsed without metadata: parent.items"]

	var r5: Dictionary = call_assign({"object_kind": "attributes", "field": "heat", "attribute_key": "heat", "value": {"kind": "json_number", "text": "2.5", "children": [], "number": 2.5}})
	var r5b: Dictionary = call_assign({"object_kind": "attributes", "field": "bogus", "attribute_key": null})
	var r5c: Dictionary = call_assign({"object_kind": "attributes", "field": "heat", "attribute_key": "heat", "value": {"kind": "json_string", "text": "hot", "children": [], "number": 0.0}})
	proof["assign_attributes"] = r5.get("ops").has(["attributes_set", "heat", 2.5]) and r5.get("ops").has(["reset", ["attributes_set", "heat", 0.5]]) and r5b.get("warnings") == ["Unknown attribute: 'bogus'"] and r5c.get("warnings") == ["Attribute value must be a number: 'hot'"]

	var r6: Dictionary = call_assign({"object_kind": "unit_type", "field": "controller", "value": {"kind": "json_string", "text": "ai", "children": [], "number": 0.0}, "fields": {"controller": {"field_repr": "controller-field", "nullable": false, "type_name": "Func"}}})
	var r6b: Dictionary = call_assign({"fields": {"health": {"field_repr": "health-field", "nullable": false, "type_name": "float"}}, "check_field_result": true})
	var r6c: Dictionary = call_assign({"object_kind": "unit_type", "field": "type", "value": {"kind": "json_string", "text": "mech", "children": [], "number": 0.0}, "fields": {"constructor": {"field_repr": "constructor-field", "nullable": false, "type_name": "Prov"}}})
	proof["assign_field_branches"] = str(r6.get("ops")).contains("controller_func") and r6b.get("returned_early") == true and r6b.get("branch") == "check_field" and str(r6c.get("ops")).contains("unit-ctor")

	var r7: Dictionary = call_assign({"object_kind": "block", "field": "consumes", "value": {"kind": "json_object", "text": "{}", "children": [], "number": 0.0}, "consumes": {"prev_builder": "prev-cons", "had_items": true, "had_liquids": false, "had_power": true, "accepted_items": true, "read_error": "bad consume", "block_name": "duo"}})
	var r7b: Dictionary = call_assign({"field": "bogus", "actual_is_anonymous": true})
	proof["assign_consumes_unknown"] = r7.get("warnings") == ["Failed to read consumers for 'duo': bad consume"] and str(r7.get("ops")).contains("reset_cons_run") and r7b.get("warnings") == ["Unknown field 'bogus' for class 'Turret'"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataPatcherAssignProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
