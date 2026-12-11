extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}


	# --- ContentParser.getType(JsonValue) (N2708, core/src/mindustry/mod/ContentParser.java)
	var value: Dictionary = {"name": "copper", "type": "item"}
	proof["content_parser_get_type_present"] = state.source_content_parser_get_type_state(value).get("value") == "item"
	proof["content_parser_get_type_missing_throws"] = state.source_content_parser_get_type_state({"name": "copper"}).get("error") == "You are missing a \"type\". It must be added before the file can be parsed."
	proof["content_parser_get_type_null_child"] = state.source_content_parser_get_type_state({"type": null}).get("value") == null and state.source_content_parser_get_type_state({"type": null}).get("error") == null
	proof["content_parser_get_type_delegates"] = state.source_content_parser_get_type_state(value) == state.source_content_parser_get_string_state(value, "type")
	proof["content_parser_get_type_extra_keys"] = state.source_content_parser_get_type_state({"type": "block", "size": "2"}).get("value") == "block"
	proof["content_parser_get_type_empty_missing"] = state.source_content_parser_get_type_state({}).get("value") == null and state.source_content_parser_get_type_state({}).get("error") != null
	proof["content_parser_get_type_verbatim"] = state.source_content_parser_get_type_state({"type": " flying "}).get("value") == " flying "
	proof["content_parser_get_type_input_untouched"] = value.size() == 2 and value.get("type") == "item"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserGetTypeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
