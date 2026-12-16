extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var def: Dictionary = {"token": "def"}
	var resolved: Dictionary = {"token": "res"}
	var r0: Dictionary = state.source_content_parser_resolve_def_state("item", def, resolved)
	proof["resolve_def_delegate_op"] = r0.get("ops")[0][0] == "resolve" and r0.get("ops")[0][1] == "item" and is_same(r0.get("ops")[0][2], def)
	proof["resolve_def_warn_true"] = r0.get("ops")[0][3] == true
	proof["resolve_def_identity"] = is_same(r0.get("resolved"), resolved)
	var r1: Dictionary = state.source_content_parser_resolve_def_state("item", null, resolved)
	proof["resolve_def_null_def"] = r1.get("ops")[0][2] == null
	var r2: Dictionary = state.source_content_parser_resolve_def_state(null, def, resolved)
	proof["resolve_def_null_base"] = r2.get("ops")[0][1] == null
	var r3: Dictionary = state.source_content_parser_resolve_def_state("", def, resolved)
	proof["resolve_def_empty_base"] = r3.get("ops")[0][1] == ""
	proof["resolve_def_ops_single"] = r0.get("ops").size() == 1
	proof["resolve_def_result_keys"] = r0.keys().size() == 2 and r0.has("resolved") and r0.has("ops")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserResolveDefProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
