extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var inst: Dictionary = {"token": "o"}
	var r0: Dictionary = state.source_content_parser_new_instance_state("Block", inst)
	proof["new_instance_returns_super"] = r0.get("instance") == inst
	proof["new_instance_identity"] = is_same(r0.get("instance"), inst)
	proof["new_instance_ops_order"] = r0.get("ops") == [["super_new_instance", "Block"], ["on_new_instance", inst, "Block"]]
	proof["new_instance_on_new_instance_args"] = is_same(r0.get("ops")[1][1], inst) and r0.get("ops")[1][2] == "Block"
	var r1: Dictionary = state.source_content_parser_new_instance_state("Item", null)
	proof["new_instance_null_instance"] = r1.get("instance") == null and r1.get("ops")[1][1] == null
	proof["new_instance_super_first"] = r0.get("ops")[0][0] == "super_new_instance"
	proof["new_instance_type_passed"] = r1.get("ops")[0] == ["super_new_instance", "Item"]
	proof["new_instance_ops_count"] = r0.get("ops").size() == 2
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserNewInstanceProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
