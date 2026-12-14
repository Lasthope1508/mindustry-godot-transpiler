extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var p: Dictionary = {"id": 1}
	var r: Dictionary = state.source_content_parser_get_json_state(p)
	proof["content_parser_get_json_identity"] = is_same(r.get("parser"), p)
	proof["content_parser_get_json_check_init_op"] = r.get("ops") == [["check_init"]]
	proof["content_parser_get_json_ops_single"] = r.get("ops", []).size() == 1
	proof["content_parser_get_json_null_parser"] = state.source_content_parser_get_json_state(null).get("parser") == null
	proof["content_parser_get_json_not_mutated"] = p == {"id": 1}
	proof["content_parser_get_json_result_keys"] = r.has("parser") and r.has("ops")
	var empty: Dictionary = {}
	proof["content_parser_get_json_empty_identity"] = is_same(state.source_content_parser_get_json_state(empty).get("parser"), empty)
	proof["content_parser_get_json_repeat_same"] = is_same(state.source_content_parser_get_json_state(p).get("parser"), p)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserGetJsonProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
