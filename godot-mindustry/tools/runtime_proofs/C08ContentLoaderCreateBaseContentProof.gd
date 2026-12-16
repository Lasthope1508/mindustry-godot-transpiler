extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0: Dictionary = state.source_content_loader_create_base_content_state(-1, null)
	proof["cbc_all_fifteen_order"] = r0.get("ops").size() == 15 and r0.get("ops")[14] == ["erekir_tech_tree_load"] and r0.get("throws") == false
	proof["cbc_first_unit_command"] = r0.get("ops")[0] == ["unit_command_load_all"] and r0.get("ops")[1] == ["team_entries_load"]
	proof["cbc_blocks_ninth"] = r0.get("ops")[8] == ["blocks_load"] and r0.get("ops")[3] == ["unit_stance_load_all"]
	var r1: Dictionary = state.source_content_loader_create_base_content_state(4, "boom")
	proof["cbc_throw_skips_rest"] = r1.get("throws") == true and r1.get("ops").size() == 5 and not r1.get("ops").has(["blocks_load"])
	var r2: Dictionary = state.source_content_loader_create_base_content_state(0, "boom")
	proof["cbc_throw_first"] = r2.get("ops") == [["unit_command_load_all"]] and r2.get("completed") == 0
	var r3: Dictionary = state.source_content_loader_create_base_content_state(14, "boom")
	proof["cbc_throw_last"] = r3.get("ops").size() == 15 and r3.get("throws") == true and r3.get("completed") == 14
	proof["cbc_completed_count"] = r0.get("completed") == 15 and r1.get("completed") == 4
	proof["cbc_error_passthrough"] = r1.get("error") == "boom" and r0.get("error") == null
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderCreateBaseContentProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
