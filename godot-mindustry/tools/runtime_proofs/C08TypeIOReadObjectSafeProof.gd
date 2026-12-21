extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_type_io_read_object_safe_state("reads1", "obj")
	proof["result_returned"] = r.get("result") == "obj"
	proof["op_shape"] = r.get("ops") == [["read_object", "reads1", false, null, true]]
	proof["box_false_mapper_null"] = r.get("ops")[0][2] == false and r.get("ops")[0][3] == null
	proof["safe_true"] = r.get("ops")[0][4] == true
	proof["completed"] = r.get("completed") == true
	proof["null_result_kept"] = state.source_type_io_read_object_safe_state("reads1", null).get("result") == null
	proof["stream_verbatim"] = state.source_type_io_read_object_safe_state("other", 1).get("ops")[0][1] == "other"
	proof["single_op"] = r.get("ops").size() == 1
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadObjectSafeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
