extends Node

const state := preload("res://src/game/SourceDataPatcherState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var converted: Dictionary = {"token": "copper"}
	var r0: Dictionary = state.source_data_patcher_convert_key_type_state("copper", "Item", converted)
	proof["convert_result_passthrough"] = r0.get("result") == converted
	proof["convert_ops_from_json"] = r0.get("ops") == [["from_json", "Item", "copper"]]
	proof["convert_arg_order_swapped"] = r0.get("ops")[0][1] == "Item" and r0.get("ops")[0][2] == "copper"
	proof["convert_type_name_kept"] = r0.get("ops")[0][1] == "Item"
	proof["convert_string_kept"] = r0.get("ops")[0][2] == "copper"
	var r1: Dictionary = state.source_data_patcher_convert_key_type_state("nope", "Item", null)
	proof["convert_null_result"] = r1.get("result") == null and r1.get("ops").size() == 1
	proof["convert_single_op"] = r0.get("ops").size() == 1
	proof["convert_identity"] = is_same(r0.get("result"), converted)
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataPatcherConvertKeyTypeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
