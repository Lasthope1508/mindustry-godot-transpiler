extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}


	# --- ContentParser.makeError(Throwable, Fi) (N2708, core/src/mindustry/mod/ContentParser.java)
	var causes_error: Dictionary = {"simple_name": "IllegalStateException", "message": "boom", "is_json_parse": false, "is_npe": false, "causes": [["IllegalStateException", "boom"]], "neat_error": "neat"}
	proof["content_parser_make_error_causes_format"] = state.source_content_parser_make_error_state(causes_error, "a.json").get("error_text") == "[lightgray]File: a.json[]\n\n[accent][[IllegalState][] boom\n"
	var json_error: Dictionary = {"simple_name": "JsonParseException", "message": "bad token", "is_json_parse": true, "is_npe": false, "causes": [], "neat_error": "neat"}
	proof["content_parser_make_error_json_parse_branch"] = state.source_content_parser_make_error_state(json_error, "a.json").get("error_text") == "[lightgray]File: a.json[]\n\n[accent][[JsonParse][] :\nbad token"
	var json_null: Dictionary = {"simple_name": "JsonParseException", "message": null, "is_json_parse": true, "is_npe": false, "causes": [["JsonParseException", null]], "neat_error": "neat"}
	proof["content_parser_make_error_json_parse_null_message_falls_through"] = state.source_content_parser_make_error_state(json_null, "a.json").get("error_text") == "[lightgray]File: a.json[]\n\n[accent][[JsonParse][] \n"
	var npe_error: Dictionary = {"simple_name": "NullPointerException", "message": null, "is_json_parse": false, "is_npe": true, "causes": [], "neat_error": "> NullPointer\n"}
	proof["content_parser_make_error_npe_neat"] = state.source_content_parser_make_error_state(npe_error, "a.json").get("error_text") == "[lightgray]File: a.json[]\n\n> NullPointer\n"
	var strip_error: Dictionary = {"simple_name": "RuntimeException", "message": "x", "is_json_parse": false, "is_npe": false, "causes": [["RuntimeException", "mindustry.a arc.b mindustry.c"]], "neat_error": "neat"}
	proof["content_parser_make_error_strips_prefixes"] = state.source_content_parser_make_error_state(strip_error, "a.json").get("error_text") == "[lightgray]File: a.json[]\n\n[accent][[Runtime][] a b c\n"
	var double_exc: Dictionary = {"simple_name": "ExceptionException", "message": "x", "is_json_parse": false, "is_npe": false, "causes": [["ExceptionException", "x"]], "neat_error": "neat"}
	proof["content_parser_make_error_exception_stripped_all"] = state.source_content_parser_make_error_state(double_exc, "a.json").get("error_text") == "[lightgray]File: a.json[]\n\n[accent][[][] x\n"
	var null_msg: Dictionary = {"simple_name": "IllegalStateException", "message": null, "is_json_parse": false, "is_npe": false, "causes": [["IllegalStateException", null]], "neat_error": "neat"}
	proof["content_parser_make_error_null_cause_message"] = state.source_content_parser_make_error_state(null_msg, "a.json").get("error_text") == "[lightgray]File: a.json[]\n\n[accent][[IllegalState][] \n"
	var multi: Dictionary = {"simple_name": "RuntimeException", "message": "outer", "is_json_parse": false, "is_npe": false, "causes": [["RuntimeException", "outer"], ["IllegalStateException", "inner"]], "neat_error": "neat"}
	proof["content_parser_make_error_multiple_causes_order"] = state.source_content_parser_make_error_state(multi, "a.json").get("error_text") == "[lightgray]File: a.json[]\n\n[accent][[Runtime][] outer\n[accent][[IllegalState][] inner\n"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserMakeErrorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
