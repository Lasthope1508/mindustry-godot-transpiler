extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var cont: Dictionary = {"token": "c"}
	var mod: Dictionary = {"token": "m"}
	var file: Dictionary = {"token": "f"}
	var r0: Dictionary = state.source_content_parser_read_state(cont, mod, file, "readFields")
	proof["read_capture_content"] = is_same(r0.get("capture").get("current_content"), cont)
	proof["read_capture_mod_file"] = is_same(r0.get("capture").get("current_mod"), mod) and is_same(r0.get("capture").get("current_file"), file)
	proof["read_queued_run"] = r0.get("capture").get("run") == "readFields"
	proof["read_post_ops_with_content"] = r0.get("post_ops") == [["to_be_parsed_remove"], ["check_null_fields"]]
	var r1: Dictionary = state.source_content_parser_read_state(null, mod, file, "x")
	proof["read_post_ops_null_content"] = r1.get("post_ops").is_empty()
	proof["read_ops_reads_add"] = r0.get("ops") == [["reads_add"]]
	proof["read_capture_identity"] = is_same(r0.get("capture").get("current_content"), cont) and r0.get("capture").get("run") == "readFields"
	var r2: Dictionary = state.source_content_parser_read_state(null, null, null, "y")
	proof["read_null_context_allowed"] = r2.get("capture").get("current_mod") == null and r2.get("capture").get("current_file") == null
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserReadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
