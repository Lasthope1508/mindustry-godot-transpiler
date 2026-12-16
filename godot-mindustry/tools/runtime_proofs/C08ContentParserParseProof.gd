extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var content: Dictionary = {"token": "c"}
	var r0: Dictionary = state.source_content_parser_parse_state("mymod", "thing", "{#}", "thing.json", "json", "block", true, true, true, null, content)
	proof["parse_happy_path_ops"] = r0.get("ops") == [["check_init"], ["set_current_file", "thing.json"], ["set_current_mod", "mymod"], ["from_json", "{\\#}"], ["locate", "block", "thing"], ["parser_parse", "mymod", "thing"], ["set_source_file", "thing.json"], ["to_be_parsed_add", content], ["set_minfo_mod", "mymod"], ["clear_current_mod"], ["clear_current_file"]] and is_same(r0.get("result"), content)
	proof["parse_json_hash_escaped"] = r0.get("json_transformed") == "{\\#}" and r0.get("minfo_mod_set") == true and r0.get("current_mod_after") == null and r0.get("current_file_after") == null
	var r1: Dictionary = state.source_content_parser_parse_state("mymod", "thing", "{#}", "thing.hjson", "hjson", "block", true, true, false, null, content)
	proof["parse_non_json_ext_no_escape"] = r1.get("json_transformed") == "{#}"
	var r2: Dictionary = state.source_content_parser_parse_state("mymod", "thing", "5", "thing.json", "json", "block", false, true, true, null, content)
	proof["parse_not_object_throws"] = r2.get("throws") == true and r2.get("error_message") == "Content JSON must be an object, not a single value." and r2.get("result") == null
	var r3: Dictionary = state.source_content_parser_parse_state("mymod", "thing", "{}", "thing.json", "json", "mech_UNUSED", true, false, true, null, content)
	proof["parse_no_parser_throws"] = r3.get("throws") == true and r3.get("error_message") == "No parsers for content type 'mech_UNUSED'"
	var r4: Dictionary = state.source_content_parser_parse_state("mymod", "thing", "{}", "thing.json", "json", "block", true, true, true, content, content)
	proof["parse_located_skips_mod"] = r4.get("located") == true and r4.get("minfo_mod_set") == false and not r4.get("ops").has(["set_minfo_mod", "mymod"])
	proof["parse_locate_short_circuit"] = r1.get("locate_checked") == false and r1.get("located") == false and r0.get("locate_checked") == true
	proof["parse_throw_keeps_context"] = r2.get("current_mod_after") == "mymod" and r2.get("current_file_after") == "thing.json" and r3.get("current_mod_after") == "mymod"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserParseProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
