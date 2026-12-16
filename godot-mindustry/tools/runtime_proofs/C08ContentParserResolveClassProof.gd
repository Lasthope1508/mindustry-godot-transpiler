extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var cls: Dictionary = {"token": "Block"}
	var r0: Dictionary = state.source_content_parser_resolve_class_state(true, "Block", cls)
	proof["resolve_class_allowed_super"] = r0.get("resolved") == cls
	var r1: Dictionary = state.source_content_parser_resolve_class_state(false, "java.lang.Runtime", cls)
	proof["resolve_class_disallowed_throws"] = r1.get("resolved") == null and r1.get("throws") == true
	proof["resolve_class_error_message_exact"] = r1.get("error_message") == "Resolving arbitrary classes (java.lang.Runtime) is not allowed. Use short names for classes only (without the package prefix)."
	proof["resolve_class_disallowed_no_super_op"] = r1.get("ops").is_empty()
	proof["resolve_class_allowed_ops"] = r0.get("ops") == [["super_resolve_class", "Block"]]
	proof["resolve_class_super_identity"] = is_same(r0.get("resolved"), cls)
	var r2: Dictionary = state.source_content_parser_resolve_class_state(false, "", null)
	proof["resolve_class_empty_name_message"] = r2.get("error_message") == "Resolving arbitrary classes () is not allowed. Use short names for classes only (without the package prefix)."
	proof["resolve_class_throws_flag"] = r0.get("throws") == false and r0.get("error_message") == null
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserResolveClassProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
