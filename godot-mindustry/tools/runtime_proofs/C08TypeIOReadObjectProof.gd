extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_type_io_read_object_state("reads1", 42)
	proof["result_returned"] = r.get("result") == 42
	proof["op_shape"] = r.get("ops") == [["read_object_boxed", "reads1", false]]
	proof["box_false"] = r.get("ops")[0][2] == false
	proof["completed"] = r.get("completed") == true
	proof["null_result_kept"] = state.source_type_io_read_object_state("reads1", null).get("result") == null
	proof["stream_verbatim"] = state.source_type_io_read_object_state("other", "x").get("ops") == [["read_object_boxed", "other", false]]
	proof["single_op"] = r.get("ops").size() == 1
	proof["no_extra_args"] = r.get("ops")[0].size() == 3
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadObjectProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
