extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var object: Dictionary = {"token": "obj"}
	var result: Dictionary = {"token": "res"}
	var json_map: Dictionary = {"keys": ["type", "name", "health"]}
	var r0: Dictionary = state.source_content_parser_read_fields_strip_state(object, json_map, true, result)
	proof["read_fields_strip_removes_type"] = not r0.get("keys").has("type")
	proof["read_fields_strip_keeps_others"] = r0.get("keys") == ["name", "health"]
	var r1: Dictionary = state.source_content_parser_read_fields_strip_state(object, json_map, false, result)
	proof["read_fields_strip_no_strip"] = r1.get("keys") == ["type", "name", "health"] and r1.get("ops").size() == 1
	var r2: Dictionary = state.source_content_parser_read_fields_strip_state(object, {"keys": ["name"]}, true, result)
	proof["read_fields_strip_missing_type"] = r2.get("keys") == ["name"] and r2.get("ops").size() == 2
	proof["read_fields_strip_ops_order"] = r0.get("ops")[0] == ["remove", "type"] and r0.get("ops")[1][0] == "read_fields"
	proof["read_fields_strip_result_identity"] = is_same(r0.get("result"), result)
	proof["read_fields_strip_object_identity"] = is_same(r0.get("ops")[1][1], object)
	proof["read_fields_strip_input_untouched"] = json_map.get("keys") == ["type", "name", "health"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserReadFieldsStripProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
