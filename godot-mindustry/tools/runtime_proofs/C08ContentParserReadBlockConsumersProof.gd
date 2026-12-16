extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r0: Dictionary = state.source_content_parser_read_block_consumers_state("conveyor", [{"name": "item", "as_string": "copper", "find_result": "copper"}, {"name": "power", "is_number": true, "as_float": 2.5}])
	proof["rbc_item_and_power"] = r0.get("ops") == [["consume_item", "copper"], ["consume_power", 2.5]]
	var r1: Dictionary = state.source_content_parser_read_block_consumers_state("conveyor", [{"name": "remove", "is_string": false, "as_string_array": ["all", "item"], "resolve_results": {"item": "ConsumeItem"}}])
	proof["rbc_remove_all_and_typed"] = r1.get("ops") == [["remove_consumers_all"], ["resolve", "ConsumeItem", "Consume"], ["remove_consumers_assignable", "ConsumeItem"]]
	var r2: Dictionary = state.source_content_parser_read_block_consumers_state("conveyor", [{"name": "remove", "is_string": true, "as_string": "bogus_type", "resolve_results": {"bogus_type": "Consume"}}])
	proof["rbc_remove_unknown_warns"] = r2.get("ops") == [["resolve", "ConsumeBogus Type", "Consume"], ["warn", "Unknown consumer type '@' (Class: @) in consume: remove.", "bogus_type", "ConsumeBogus Type"]]
	var r3: Dictionary = state.source_content_parser_read_block_consumers_state("conveyor", [{"name": "items", "is_array": true, "read_value_result": ["a"]}, {"name": "items", "is_string": true, "read_value_result": "b"}, {"name": "items", "read_value_result": "c"}, {"name": "liquids", "is_array": true, "read_value_result": ["d"]}])
	proof["rbc_items_branches"] = r3.get("ops") == [["consume_items_array", ["a"]], ["consume_items_single", "b"], ["consume", "ConsumeItems", "c"], ["consume_liquids_array", ["d"]]]
	var r4: Dictionary = state.source_content_parser_read_block_consumers_state("conveyor", [{"name": "itemsBoost", "is_array": false, "read_value_result": "x"}, {"name": "liquidsBoost", "is_array": true, "read_value_result": ["y"]}, {"name": "coolant", "read_value_result": "z"}])
	proof["rbc_boost_variants"] = r4.get("ops") == [["consume", "ConsumeItems", "x", "boost"], ["consume_liquids_array", ["y"], "boost"], ["consume", "ConsumeCoolant", "z"]]
	var r5: Dictionary = state.source_content_parser_read_block_consumers_state("conveyor", [{"name": "power", "is_number": false, "read_value_result": "p"}, {"name": "powerBuffered", "as_float": 10.0}, {"name": "itemCharged", "read_value_result": "q"}])
	proof["rbc_power_branches"] = r5.get("ops") == [["consume", "ConsumePower", "p"], ["consume_power_buffered", 10.0], ["consume", "ConsumeItemCharged", "q"]]
	var r6: Dictionary = state.source_content_parser_read_block_consumers_state("conveyor", [{"name": "item", "as_string": "lead", "find_result": "lead"}, {"name": "bogus"}, {"name": "power", "is_number": true, "as_float": 1.0}])
	proof["rbc_unknown_throws_partial"] = r6.get("throws") == true and r6.get("error_message") == "Unknown consumption type: 'bogus' for block 'conveyor'." and r6.get("ops") == [["consume_item", "lead"]] and r6.get("removed_consumes") == false
	proof["rbc_removed_consumes"] = r0.get("removed_consumes") == true and r0.get("throws") == false and r0.get("error_message") == null
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserReadBlockConsumersProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
