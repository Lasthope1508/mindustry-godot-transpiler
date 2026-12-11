extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}


	# --- ContentParser.getString(JsonValue, String) (N2708, core/src/mindustry/mod/ContentParser.java)
	var value: Dictionary = {"name": "copper", "type": "item", "desc": null}
	proof["content_parser_get_string_present"] = state.source_content_parser_get_string_state(value, "name").get("value") == "copper"
	proof["content_parser_get_string_missing_throws"] = state.source_content_parser_get_string_state(value, "size").get("error") == "You are missing a \"size\". It must be added before the file can be parsed." and state.source_content_parser_get_string_state(value, "size").get("value") == null
	proof["content_parser_get_string_null_child"] = state.source_content_parser_get_string_state(value, "desc").get("value") == null and state.source_content_parser_get_string_state(value, "desc").get("error") == null
	proof["content_parser_get_string_present_no_error"] = state.source_content_parser_get_string_state(value, "type").get("error") == null
	proof["content_parser_get_string_empty_missing"] = state.source_content_parser_get_string_state({}, "name").get("error") == "You are missing a \"name\". It must be added before the file can be parsed."
	proof["content_parser_get_string_key_in_message"] = state.source_content_parser_get_string_state(value, "weird key").get("error").contains("\"weird key\"")
	proof["content_parser_get_string_other_keys_ignored"] = state.source_content_parser_get_string_state(value, "type").get("value") == "item"
	proof["content_parser_get_string_input_untouched"] = value.size() == 3 and value.get("name") == "copper"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserGetStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
