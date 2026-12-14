extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var cls: Dictionary = {"name": "Block"}
	var r: Dictionary = state.source_content_parser_resolve_state("Block", cls)
	proof["content_parser_resolve_delegate_op"] = r.get("ops") == [["resolve", "Block", null]]
	proof["content_parser_resolve_identity"] = is_same(r.get("resolved"), cls)
	proof["content_parser_resolve_ops_single"] = r.get("ops", []).size() == 1
	proof["content_parser_resolve_null_result"] = state.source_content_parser_resolve_state("Nope", null).get("resolved") == null
	proof["content_parser_resolve_base_verbatim"] = state.source_content_parser_resolve_state("a b", cls).get("ops")[0][1] == "a b"
	proof["content_parser_resolve_empty_base"] = state.source_content_parser_resolve_state("", cls).get("ops")[0][1] == ""
	proof["content_parser_resolve_def_null"] = r.get("ops")[0][2] == null
	proof["content_parser_resolve_result_keys"] = r.has("resolved") and r.has("ops")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserResolveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
