extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func call_read(overrides: Dictionary) -> Dictionary:
	var a: Dictionary = {
		"type_name": "Block", "element_type_name": null, "key_type_name": null,
		"json_is_array": false, "json_is_string": false, "json_string": "",
		"json_name": null, "json_size": 0, "json_children": [], "json_floats": [],
		"has_class_parser": false, "class_parser_result": null, "class_parser_error": null,
		"env_values": {}, "from_json_result": null, "payload_unit": null, "payload_block": null,
		"locate_results": {}, "is_content_assignable": false, "content_type": null,
		"type_simple_name": "Block", "current_mod_name": null, "content_by_name": {},
		"super_result": {"token": "super"},
	}
	for key in overrides:
		a[key] = overrides[key]
	return state.source_content_parser_internal_read_state(a["type_name"], a["element_type_name"], a["key_type_name"], a["json_is_array"], a["json_is_string"], a["json_string"], a["json_name"], a["json_size"], a["json_children"], a["json_floats"], a["has_class_parser"], a["class_parser_result"], a["class_parser_error"], a["env_values"], a["from_json_result"], a["payload_unit"], a["payload_block"], a["locate_results"], a["is_content_assignable"], a["content_type"], a["type_simple_name"], a["current_mod_name"], a["content_by_name"], a["super_result"])


func _ready() -> void:
	var proof: Dictionary = {}

	var parsed: Dictionary = {"token": "parsed"}
	var r0: Dictionary = call_read({"has_class_parser": true, "class_parser_result": parsed})
	var r0b: Dictionary = call_read({"has_class_parser": true, "class_parser_error": {"runtime": true, "message": "boom"}})
	var r0c: Dictionary = call_read({"has_class_parser": true, "class_parser_error": {"runtime": false, "message": "checked"}})
	proof["internal_read_class_parser"] = is_same(r0.get("result"), parsed) and r0.get("branch") == "class_parser" and r0b.get("error_kind") == "runtime" and r0b.get("error_message") == "boom" and r0c.get("error_kind") == "runtime_wrapped"

	var r1: Dictionary = call_read({"type_name": "Integer", "json_is_array": true, "json_children": [[true, "terrestrial", "terrestrial"], [true, "space", "space"]], "env_values": {"terrestrial": 1, "space": 4}})
	var r1b: Dictionary = call_read({"type_name": "int", "json_is_array": true, "json_children": [[true, "terrestrial", "terrestrial"], [false, "", "5"]], "env_values": {"terrestrial": 1}})
	var r1c: Dictionary = call_read({"type_name": "Integer", "json_is_string": true, "json_string": "5"})
	proof["internal_read_env_bits"] = r1.get("result") == 5 and r1.get("branch") == "env_bits" and r1b.get("error_kind") == "serialization" and r1b.get("error_message") == "Integer bitfield values must all be strings. Found: 5" and r1c.get("branch") == "super" and r1c.get("array_checked") == true

	var item_result: Dictionary = {"token": "item-stack"}
	var r2: Dictionary = call_read({"type_name": "ItemStack", "json_is_string": true, "json_string": "copper/3", "from_json_result": item_result})
	var r2b: Dictionary = call_read({"type_name": "PayloadStack", "json_is_string": true, "json_string": "dagger/xx", "payload_unit": "dagger-unit", "payload_block": "wall"})
	var r2c: Dictionary = call_read({"type_name": "PayloadStack", "json_is_string": true, "json_string": "wall/2", "payload_block": "wall-block"})
	var r2d: Dictionary = call_read({"type_name": "PayloadStack", "json_is_string": true, "json_string": "nope/1"})
	proof["internal_read_item_payload_slash"] = is_same(r2.get("result"), item_result) and r2.get("ops")[1] == ["from_json", "ItemStack", "{item: copper, amount: 3}"] and r2b.get("result") == {"kind": "PayloadStack", "content": "dagger-unit", "amount": 1} and r2b.get("payload_block_checked") == false and r2c.get("result").get("content") == "wall-block" and r2c.get("payload_block_checked") == true and r2d.get("result").get("content") == "router"

	var liquid_result: Dictionary = {"token": "liquid-stack"}
	var r3: Dictionary = call_read({"type_name": "ConsumeLiquid", "json_is_string": true, "json_string": "water/0.5", "from_json_result": liquid_result})
	var r3b: Dictionary = call_read({"type_name": "Rect", "json_is_array": true, "json_size": 4, "json_floats": [1.0, 2.0, 3.0, 4.0]})
	var r3c: Dictionary = call_read({"type_name": "Rect", "json_is_array": true, "json_size": 3, "json_floats": [1.0, 2.0, 3.0]})
	proof["internal_read_liquid_rect"] = is_same(r3.get("result"), liquid_result) and r3.get("branch") == "consume_liquid" and r3.get("ops")[1] == ["from_json", "ConsumeLiquid", "{liquid: water, amount: 0.5}"] and r3b.get("result") == {"kind": "Rect", "x": 1.0, "y": 2.0, "width": 3.0, "height": 4.0} and r3c.get("branch") == "super"

	var r4: Dictionary = call_read({"type_name": "UnlockableContent", "json_is_string": true, "json_string": "duo", "locate_results": {"unit": "duo-unit"}})
	var r4b: Dictionary = call_read({"type_name": "UnlockableContent", "json_is_string": true, "json_string": "nope", "json_name": "item"})
	proof["internal_read_unlockable_locate"] = r4.get("result") == "duo-unit" and r4.get("ops").size() == 4 and r4.get("ops")[3] == ["locate", "unit", "duo"] and r4b.get("error_message") == "\"item\": No content found with name 'nope'." and r4b.get("ops").size() == 6

	var r5: Dictionary = call_read({"is_content_assignable": true, "content_type": "block", "json_is_string": true, "json_string": "wall", "current_mod_name": "mymod", "content_by_name": {"wall": "vanilla-wall"}})
	var r5b: Dictionary = call_read({"is_content_assignable": true, "content_type": "block", "json_is_string": true, "json_string": "wall", "current_mod_name": "mymod", "content_by_name": {"mymod-wall": "mod-wall", "wall": "vanilla-wall"}})
	proof["internal_read_content_lookup"] = r5.get("result") == "vanilla-wall" and r5.get("ops")[1] == ["get_by_name", "block", "mymod-wall"] and r5.get("ops")[2] == ["get_by_name", "block", "wall"] and r5b.get("result") == "mod-wall" and r5b.get("ops").size() == 2

	var r6: Dictionary = call_read({"is_content_assignable": true, "json_is_string": true, "json_string": "wall"})
	var r6b: Dictionary = call_read({"is_content_assignable": true, "content_type": "block", "json_is_string": true, "json_string": "nope", "json_name": "block"})
	var r6c: Dictionary = call_read({"type_name": "ItemStack", "json_is_string": true, "json_string": "copper/"})
	proof["internal_read_throw_messages"] = r6.get("error_message") == "No content type for class: Block" and r6b.get("error_message") == "\"block\": No block found with name 'nope'.\nMake sure 'nope' is spelled correctly, and that it really exists!\nThis may also occur because its file failed to parse." and r6c.get("error_kind") == "index_out_of_bounds"

	var r7: Dictionary = call_read({"type_name": null, "element_type_name": "Item", "key_type_name": "String"})
	var r7b: Dictionary = call_read({"json_is_string": true, "json_string": "a/b"})
	proof["internal_read_super_fallthrough"] = r7.get("branch") == "super" and r7.get("ops") == [["super_read_value", null, "Item", "String"]] and r7b.get("branch") == "super" and r7b.get("string_checked") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserInternalReadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
