extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_logic_filter_build_state("print 1")
	proof["logic_build_button_op"] = r.get("ops")[0] == ["table_button_image", "pencil", 24.0, 4, 12.0]
	proof["logic_build_label"] = r.get("ops")[1] == ["table_add", "@filter.option.code"]
	proof["logic_build_handler"] = r.get("handler_ops") == [["logic_show", "print 1", null, true, "set_code"]]
	var rn: Dictionary = state.source_logic_filter_build_state(null)
	proof["logic_build_null_code"] = rn.get("handler_ops") == [["logic_show", null, null, true, "set_code"]] and rn.get("ops") == r.get("ops")
	proof["logic_build_keys"] = r.keys() == ["ops", "handler_ops"]
	proof["logic_build_ops_count"] = r.get("ops").size() == 2 and r.get("handler_ops").size() == 1
	proof["logic_build_handler_setter"] = r.get("handler_ops")[0][4] == "set_code" and r.get("handler_ops")[0][3] == true
	proof["logic_build_code_passthrough"] = state.source_logic_filter_build_state("").get("handler_ops")[0][1] == ""
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LogicFilterBuildProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
