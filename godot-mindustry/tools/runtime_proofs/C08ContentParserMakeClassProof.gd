extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var inst: Dictionary = {"token": "made"}
	var r0: Dictionary = state.source_content_parser_make_class_state("Item", true, inst, false)
	proof["make_class_instance_identity"] = is_same(r0.get("instance"), inst) and r0.get("throws") == false
	proof["make_class_ops_order"] = r0.get("ops") == [["get_declared_constructor", "Item"], ["set_accessible", true], ["new_instance"]]
	proof["make_class_no_arg_constructor"] = r0.get("ops")[0].size() == 2
	proof["make_class_set_accessible"] = r0.get("ops")[1] == ["set_accessible", true]
	var r1: Dictionary = state.source_content_parser_make_class_state("Item", false, inst, false)
	proof["make_class_missing_constructor_throws"] = r1.get("throws") == true and r1.get("instance") == null
	proof["make_class_missing_ops_truncated"] = r1.get("ops") == [["get_declared_constructor", "Item"]]
	var r2: Dictionary = state.source_content_parser_make_class_state("Item", true, inst, true)
	proof["make_class_instance_throws_wrapped"] = r2.get("throws") == true and r2.get("instance") == null
	proof["make_class_instance_throws_ops_complete"] = r2.get("ops").size() == 3
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserMakeClassProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
