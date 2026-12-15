extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var types: Array = [{"type_name": "item", "empty": false, "base_class": "Item"}, {"type_name": "block", "empty": true, "base_class": "Block"}, {"type_name": "unit", "empty": false, "base_class": "UnitType"}]
	var r0: Dictionary = state.source_content_parser_init_state(types)
	proof["init_puts_nonempty"] = r0.get("content_types").get("Item") == "item" and r0.get("content_types").get("UnitType") == "unit"
	proof["init_skips_empty"] = not r0.get("content_types").has("Block")
	proof["init_order_preserved"] = r0.get("put_order") == ["item", "unit"]
	proof["init_base_class_key"] = r0.get("content_types").keys().has("Item")
	var r1: Dictionary = state.source_content_parser_init_state([{"type_name": "item", "empty": true, "base_class": "Item"}])
	proof["init_all_empty"] = r1.get("content_types").is_empty() and r1.get("put_order").is_empty()
	proof["init_content_types_size"] = r0.get("content_types").size() == 2
	proof["init_visited_all"] = r0.get("visited") == ["item", "block", "unit"]
	var r2: Dictionary = state.source_content_parser_init_state([{"type_name": "a", "empty": false, "base_class": "X"}, {"type_name": "b", "empty": false, "base_class": "X"}])
	proof["init_later_overwrites_same_base"] = r2.get("content_types") == {"X": "b"} and r2.get("put_order") == ["a", "b"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserInitProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
