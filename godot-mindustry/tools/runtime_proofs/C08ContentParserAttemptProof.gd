extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var file: Dictionary = {"name": "copper.json", "path": "items/copper.json"}
	var mod: Dictionary = {"errored_content": []}
	var content: Dictionary = {"token": "copper", "minfo": {"mod": mod, "source_file": file, "error": null}}
	var error: Dictionary = {"message": "boom", "is_json_parse": false, "is_npe": false, "causes": [["IllegalArgumentException", "bad"]], "neat_error": ""}
	var clean: Dictionary = state.source_content_parser_attempt_state(content, false, error)
	proof["clean_run"] = clean.get("ran") == true and clean.get("throws") == false
	proof["clean_not_marked"] = clean.get("marked") == false and clean.get("dispatch") == null
	var thrown: Dictionary = state.source_content_parser_attempt_state(content, true, error)
	proof["throw_marks"] = thrown.get("marked") == true and thrown.get("errored_content") == ["copper"]
	proof["throw_dispatch_err"] = thrown.get("dispatch") == "err" and thrown.get("log_message") == "Error loading content: items/copper.json"
	var errored: Dictionary = {"token": "tin", "minfo": {"mod": mod, "source_file": file, "error": "old"}}
	proof["already_errored_not_overwritten"] = state.source_content_parser_attempt_state(errored, true, error).get("marked") == false
	proof["no_minfo_no_mark"] = state.source_content_parser_attempt_state({"token": "x", "minfo": null}, true, error).get("marked") == false
	proof["null_content_rethrows"] = state.source_content_parser_attempt_state(null, true, error).get("throws") == true
	proof["content_not_mutated"] = content.get("minfo").get("error") == null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserAttemptProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
