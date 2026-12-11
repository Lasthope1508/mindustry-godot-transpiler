extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}


	# --- ContentParser.markError(Content, Throwable) (N2708, core/src/mindustry/mod/ContentParser.java)
	var mod: Dictionary = {"name": "mymod", "errored_content": []}
	var file: Dictionary = {"name": "copper.json", "path": "mods/mymod/content/copper.json"}
	var content: Dictionary = {"token": "copper", "minfo": {"mod": mod, "source_file": file, "error": null, "base_error": null}}
	var error: Dictionary = {"simple_name": "IllegalStateException", "message": "boom mindustry.core arc.util", "is_json_parse": false, "is_npe": false, "causes": [["IllegalStateException", "boom mindustry.core arc.util"]], "neat_error": "neat"}
	var result: Dictionary = state.source_content_parser_mark_error_content_state(content, error)
	proof["content_parser_mark_error_content_delegates"] = result.get("marked") == true and result.get("dispatch") == "err"
	proof["content_parser_mark_error_content_null_minfo_noop"] = state.source_content_parser_mark_error_content_state({"token": "x", "minfo": null}, error).get("marked") == false and state.source_content_parser_mark_error_content_state({"token": "x", "minfo": null}, error).get("minfo") == null
	var errored: Dictionary = {"token": "copper", "minfo": {"mod": mod, "source_file": file, "error": "old", "base_error": null}}
	proof["content_parser_mark_error_content_already_errored_noop"] = state.source_content_parser_mark_error_content_state(errored, error).get("marked") == false and state.source_content_parser_mark_error_content_state(errored, error).get("minfo").get("error") == "old"
	proof["content_parser_mark_error_content_errored_append"] = result.get("errored_content") == ["copper"]
	proof["content_parser_mark_error_content_log_message"] = result.get("log_message") == "Error loading content: mods/mymod/content/copper.json"
	proof["content_parser_mark_error_content_error_text"] = result.get("minfo").get("error") == "[lightgray]File: copper.json[]\n\n[accent][[IllegalState][] boom core util\n"
	proof["content_parser_mark_error_content_base_error"] = result.get("minfo").get("base_error").get("message") == "boom mindustry.core arc.util"
	proof["content_parser_mark_error_content_input_untouched"] = mod.get("errored_content") == [] and content.get("minfo").get("error") == null
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserMarkErrorContentProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
