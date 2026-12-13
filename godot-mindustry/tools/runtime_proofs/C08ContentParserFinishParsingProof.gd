extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var file: Dictionary = {"name": "a.json", "path": "a.json"}
	var mod: Dictionary = {"errored_content": []}
	var content: Dictionary = {"token": "a", "minfo": {"mod": mod, "source_file": file, "error": null}}
	var error: Dictionary = {"message": "boom", "is_json_parse": false, "is_npe": false, "causes": [], "neat_error": ""}
	var reads: Array = [{"name": "r1", "run_throws": true, "current_content": content, "error": error}, {"name": "r2", "run_throws": false, "current_content": content, "error": error}]
	var postreads: Array = [{"name": "p1", "run_throws": false, "current_content": content, "error": error}]
	var done: Dictionary = state.source_content_parser_finish_parsing_state(reads, postreads)
	proof["attempt_order"] = done.get("attempted") == ["r1", "r2", "p1"]
	proof["marked_only_throwers"] = done.get("marked") == ["r1"]
	proof["queues_cleared"] = done.get("reads") == [] and done.get("postreads") == [] and done.get("to_be_parsed") == []
	proof["current_nulled"] = done.get("current_mod") == null and done.get("current_file") == null
	proof["ops_order"] = done.get("ops") == [["reads_each_attempt"], ["postreads_each_attempt"], ["reads_clear"], ["postreads_clear"], ["to_be_parsed_clear"]]
	proof["empty_queues"] = state.source_content_parser_finish_parsing_state([], []).get("attempted") == []
	proof["throw_does_not_stop_queue"] = done.get("attempted").size() == 3
	proof["inputs_not_mutated"] = reads.size() == 2 and postreads.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserFinishParsingProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
