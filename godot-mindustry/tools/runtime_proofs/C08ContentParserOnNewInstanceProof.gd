extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var obj: Dictionary = {"id": 1}
	var typ: Dictionary = {"name": "Block"}
	var r: Dictionary = state.source_content_parser_on_new_instance_state(obj, typ)
	proof["content_parser_on_new_instance_object_identity"] = is_same(r.get("object"), obj)
	proof["content_parser_on_new_instance_type_identity"] = is_same(r.get("type"), typ)
	proof["content_parser_on_new_instance_no_ops"] = r.get("ops", [1]).is_empty()
	proof["content_parser_on_new_instance_null_object"] = state.source_content_parser_on_new_instance_state(null, typ).get("object") == null
	proof["content_parser_on_new_instance_null_type"] = state.source_content_parser_on_new_instance_state(obj, null).get("type") == null
	proof["content_parser_on_new_instance_not_mutated"] = obj == {"id": 1}
	proof["content_parser_on_new_instance_result_keys"] = r.has("object") and r.has("type") and r.has("ops")
	proof["content_parser_on_new_instance_ops_is_array"] = r.get("ops") is Array

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserOnNewInstanceProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
