extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}


	# --- Mods.handleContentError(Content, Throwable) (N2708, core/src/mindustry/mod/Mods.java)
	var mod: Dictionary = {"name": "mymod", "errored_content": []}
	var file: Dictionary = {"name": "copper.json", "path": "mods/mymod/content/copper.json"}
	var content: Dictionary = {"token": "copper", "minfo": {"mod": mod, "source_file": file, "error": null, "base_error": null}}
	var error: Dictionary = {"simple_name": "IllegalStateException", "message": "boom mindustry.core arc.util", "is_json_parse": false, "is_npe": false, "causes": [["IllegalStateException", "boom mindustry.core arc.util"]], "neat_error": "neat"}
	var result: Dictionary = state.source_mods_handle_content_error_state(content, error)
	proof["mods_handle_content_error_delegates"] = result.get("marked") == true and result.get("dispatch") == "err"
	proof["mods_handle_content_error_null_minfo_noop"] = state.source_mods_handle_content_error_state({"token": "x", "minfo": null}, error).get("marked") == false
	var errored: Dictionary = {"token": "copper", "minfo": {"mod": mod, "source_file": file, "error": "old", "base_error": null}}
	proof["mods_handle_content_error_already_errored_noop"] = state.source_mods_handle_content_error_state(errored, error).get("marked") == false and state.source_mods_handle_content_error_state(errored, error).get("minfo").get("error") == "old"
	proof["mods_handle_content_error_errored_append"] = result.get("errored_content") == ["copper"]
	proof["mods_handle_content_error_log_message"] = result.get("log_message") == "Error loading content: mods/mymod/content/copper.json"
	proof["mods_handle_content_error_error_text"] = result.get("minfo").get("error") == "[lightgray]File: copper.json[]\n\n[accent][[IllegalState][] boom core util\n"
	proof["mods_handle_content_error_base_error"] = result.get("minfo").get("base_error").get("simple_name") == "IllegalStateException"
	proof["mods_handle_content_error_input_untouched"] = mod.get("errored_content") == [] and content.get("minfo").get("error") == null
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsHandleContentErrorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
