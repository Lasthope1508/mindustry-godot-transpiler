extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func meta(overrides: Dictionary) -> Dictionary:
	var m: Dictionary = {"field_name": "health", "field_type": "float", "element_type": null, "key_type": null, "seq_assignable": false, "object_set_assignable": false, "map_assignable": false, "field_obj_kind": null, "read_result": 42, "error": null}
	for key in overrides:
		m[key] = overrides[key]
	return m


func child(overrides: Dictionary) -> Dictionary:
	var c: Dictionary = {"name": "health", "trace": "trace-health", "is_object": false, "has_add": false, "add_is_boolean": false, "add_boolean": false, "metadata": meta({})}
	for key in overrides:
		c[key] = overrides[key]
	return c


func call_read(overrides: Dictionary) -> Dictionary:
	var a: Dictionary = {
		"object_name": "duo", "type_name": "mindustry.world.blocks.defense.turrets.ItemTurret",
		"type_simple_name": "ItemTurret", "json_is_object": true, "json_repr": "{}",
		"research": null, "children": [], "ignore_unknown_fields": false,
		"current_content_source": null, "allow_patching": true, "current_file": "duo.json",
		"is_unlockable": false, "unlock_name": null, "unlock_kind": null,
		"current_mod_name": "mymod", "current_mod": "mod-token", "last_node": null,
		"node_parent": null, "node_objectives_contains_produce": false,
		"parent_found": null, "parent_planet": null, "parent_children_contains": false,
		"research_requirements_result": "reqs", "planet_find_result": "serpulo",
		"map_fallback_name": "fallback-parent",
	}
	for key in overrides:
		a[key] = overrides[key]
	return state.source_content_parser_read_fields_state(a["object_name"], a["type_name"], a["type_simple_name"], a["json_is_object"], a["json_repr"], a["research"], a["children"], a["ignore_unknown_fields"], a["current_content_source"], a["allow_patching"], a["current_file"], a["is_unlockable"], a["unlock_name"], a["unlock_kind"], a["current_mod_name"], a["current_mod"], a["last_node"], a["node_parent"], a["node_objectives_contains_produce"], a["parent_found"], a["parent_planet"], a["parent_children_contains"], a["research_requirements_result"], a["planet_find_result"], a["map_fallback_name"])


func _ready() -> void:
	var proof: Dictionary = {}

	var r0: Dictionary = call_read({"json_is_object": false, "json_repr": "[1,2]"})
	var r0b: Dictionary = call_read({"children": [child({})]})
	proof["read_fields_not_object"] = r0.get("throws") == true and r0.get("error_message") == "Expecting an object, but found: '[1,2]'" and r0.get("research_removed") == false and r0.get("ops").is_empty() and r0b.get("applied") == [["set", "health", 42]] and r0b.get("ops")[0] == ["remove", "research"] and r0b.get("to_be_parsed_removed") == true

	var r1: Dictionary = call_read({"children": [child({"name": "bogus field", "metadata": null})]})
	var r1b: Dictionary = call_read({"ignore_unknown_fields": true, "current_content_source": "duo.json", "children": [child({"name": "bogus", "metadata": null}), child({})]})
	proof["read_fields_unknown_field"] = r1.get("error_message") == "Field not found: bogus field (mindustry.world.blocks.defense.turrets.ItemTurret)" and r1.get("error_traces") == ["trace-health"] and r1.get("ops")[3] == ["fields_get", "bogus_field"] and r1b.get("throws") == false and r1b.get("ops")[4] == ["warn", "[duo.json]: Unknown field 'bogus' for class 'ItemTurret'"] and r1b.get("applied").size() == 1

	var r2: Dictionary = call_read({"children": [child({"name": "ammo", "is_object": true, "has_add": true, "metadata": meta({"field_name": "ammo", "field_type": "Seq", "seq_assignable": true, "field_obj_kind": "Seq", "read_result": "ammo-seq"})})]})
	var r2b: Dictionary = call_read({"children": [child({"name": "flags", "is_object": true, "has_add": true, "metadata": meta({"field_name": "flags", "field_type": "ObjectSet", "object_set_assignable": true, "field_obj_kind": "other"})})]})
	proof["read_fields_add_seq_set"] = r2.get("applied") == [["add_all", "Seq", "ammo", "ammo-seq"]] and r2.get("ops")[4] == ["read_value", "Seq", null, "add", null] and r2b.get("error_message") == "This should be impossible" and r2b.get("error_traces") == ["flags (mindustry.world.blocks.defense.turrets.ItemTurret)"]

	var r3: Dictionary = call_read({"children": [child({"name": "costs", "is_object": true, "has_add": true, "add_is_boolean": true, "add_boolean": true, "metadata": meta({"field_name": "costs", "field_type": "ObjectFloatMap", "map_assignable": true, "field_obj_kind": "ObjectFloatMap", "read_result": "cost-map"})})]})
	var r3b: Dictionary = call_read({"children": [child({"name": "costs", "is_object": true, "has_add": true, "add_is_boolean": true, "add_boolean": false, "metadata": meta({"field_name": "costs", "field_type": "ObjectMap", "map_assignable": true, "field_obj_kind": "ObjectMap", "read_result": "cost-map"})})]})
	var get_count: int = 0
	for op in r3.get("ops"):
		if op[0] == "get_field":
			get_count += 1
	proof["read_fields_merge_map"] = r3.get("applied") == [["put_all", "ObjectFloatMap", "costs", "cost-map"]] and r3.get("ops")[4] == ["remove", "add"] and get_count == 4 and r3b.get("applied") == [["set", "costs", "cost-map"]]

	var r4: Dictionary = call_read({"children": [child({"metadata": meta({"error": {"kind": "illegal_access", "message": "x"}})})]})
	var r4b: Dictionary = call_read({"children": [child({"metadata": meta({"error": {"kind": "serialization", "message": "bad value"}})})]})
	var r4c: Dictionary = call_read({"children": [child({"metadata": meta({"error": {"kind": "runtime", "message": "npe"}})})]})
	proof["read_fields_field_errors"] = r4.get("error_message") == "Error accessing field: health (mindustry.world.blocks.defense.turrets.ItemTurret)" and r4.get("error_traces").is_empty() and r4b.get("error_traces") == ["health (mindustry.world.blocks.defense.turrets.ItemTurret)"] and r4c.get("error_message") == "npe" and r4c.get("error_traces") == ["trace-health", "health (mindustry.world.blocks.defense.turrets.ItemTurret)"]

	var r5: Dictionary = call_read({"is_unlockable": true, "unlock_name": "duo", "unlock_kind": "Block", "last_node": "old-node", "research": {"is_string": true, "as_string": "scatter"}, "parent_found": "scatter-node", "parent_planet": "serpulo"})
	proof["read_fields_research_string"] = r5.get("postread_added") == true and r5.get("node").get("requirements") == "empty" and r5.get("node").get("research_name") == "scatter" and r5.get("ops").has(["remove_node", "old-node"]) and r5.get("postread_ops").has(["find_parent", ["scatter", "mymod-scatter", "fallback-parent"]]) and r5.get("postread_ops").has(["setup_requirements", "reqs"]) and r5.get("postread_ops")[-1] == ["set_planet", "serpulo"]

	var r6: Dictionary = call_read({"is_unlockable": true, "unlock_name": "copper", "unlock_kind": "Item", "research": {"is_string": false, "parent": null, "has_requirements": true, "requirements_result": "custom-reqs", "has_objectives": true, "objectives_result": "objs", "has_planet": true, "planet": "serpulo", "root": true, "name": null, "requires_unlock": true}})
	proof["read_fields_research_object_root"] = r6.get("node").get("requirements") == "custom-reqs" and r6.get("postread_ops").has(["objectives_add_all", "objs"]) and r6.get("postread_ops").has(["objectives_add_produce", "copper"]) and not r6.get("postread_ops").has(["setup_requirements", "reqs"]) and r6.get("postread_ops").has(["set_root", "copper", true]) and r6.get("postread_ops")[-1] == ["roots_add", "copper"]

	var r7: Dictionary = call_read({"is_unlockable": true, "unlock_name": "duo", "allow_patching": false, "research": {"is_string": true, "as_string": "scatter"}})
	var r7b: Dictionary = call_read({"is_unlockable": true, "unlock_name": "duo", "research": {"is_string": true, "as_string": "ghost"}})
	var r7c: Dictionary = call_read({"is_unlockable": true, "unlock_name": "duo", "research": {"is_string": false, "parent": null}})
	proof["read_fields_research_warns"] = r7.get("returned_early") == true and r7.get("postread_added") == false and r7.get("ops")[-1] == ["warn", "Modifying the tech tree is not allowed (duo.json)"] and r7b.get("postread_ops")[-1] == ["warn", "Content 'ghost' isn't in the tech tree, but 'duo' requires it to be researched."] and r7c.get("postread_ops")[-1] == ["warn", "duo is not a root node, and does not have a `parent: ` property. Ignoring."]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserReadFieldsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
