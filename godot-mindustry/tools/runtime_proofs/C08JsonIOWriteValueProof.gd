extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_write_value_state(true, "copper", {"name": "copper"}, "Item", null, false)
	proof["mappable_name_written"] = r.get("written") == "copper"
	proof["op_shape"] = r.get("ops") == [["get_writer"], ["writer_value", "copper"]]
	proof["completed"] = r.get("completed") == true and r.get("error") == ""
	var s: Dictionary = state.source_json_io_write_value_state(false, null, 42, "int", "elem", false)
	proof["super_leg_ops"] = s.get("ops") == [["super_write_value", 42, "int", "elem"]]
	proof["super_called_flag"] = s.get("super_called") == true and r.get("super_called") == false
	proof["null_value_super"] = state.source_json_io_write_value_state(false, null, null, null, null, false).get("super_called") == true
	var e: Dictionary = state.source_json_io_write_value_state(true, "copper", {"name": "copper"}, "Item", null, true)
	proof["writer_throw_wrapped"] = e.get("error") == "RuntimeException" and e.get("completed") == false
	proof["throw_no_super"] = e.get("super_called") == false
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOWriteValueProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
