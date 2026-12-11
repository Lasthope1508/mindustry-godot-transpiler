extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}


	# --- ContentParser.markError(Content, LoadedMod, Fi, Throwable) (N2708, core/src/mindustry/mod/ContentParser.java)
	var content: Dictionary = {"token": "copper", "minfo": {"mod": null, "source_file": null, "error": null, "base_error": null}}
	var mod: Dictionary = {"name": "mymod", "errored_content": ["lead"]}
	var file: Dictionary = {"name": "copper.json", "path": "mods/mymod/content/copper.json"}
	var error: Dictionary = {"simple_name": "IllegalStateException", "message": "boom mindustry.core arc.util", "is_json_parse": false, "is_npe": false, "causes": [["IllegalStateException", "boom mindustry.core arc.util"]], "neat_error": "neat"}
	var result: Dictionary = state.source_content_parser_mark_error_state(content, mod, file, error)
	proof["content_parser_mark_error_marked"] = result.get("marked") == true and result.get("dispatch") == "err"
	proof["content_parser_mark_error_log_message"] = result.get("log_message") == "Error loading content: mods/mymod/content/copper.json"
	proof["content_parser_mark_error_minfo_fields"] = result.get("minfo").get("mod").get("name") == "mymod" and result.get("minfo").get("source_file").get("name") == "copper.json"
	proof["content_parser_mark_error_error_text"] = result.get("minfo").get("error") == "[lightgray]File: copper.json[]\n\n[accent][[IllegalState][] boom core util\n"
	proof["content_parser_mark_error_base_error"] = result.get("minfo").get("base_error").get("simple_name") == "IllegalStateException"
	proof["content_parser_mark_error_errored_append"] = result.get("errored_content") == ["lead", "copper"]
	proof["content_parser_mark_error_null_mod"] = state.source_content_parser_mark_error_state(content, null, file, error).get("errored_content") == null and state.source_content_parser_mark_error_state(content, null, file, error).get("minfo").get("mod") == null
	proof["content_parser_mark_error_input_untouched"] = mod.get("errored_content") == ["lead"] and content.get("minfo").get("error") == null
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserMarkErrorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
