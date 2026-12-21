extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_type_io_read_object_boxed_state("reads1", true, "boxed")
	proof["result_returned"] = r.get("result") == "boxed"
	proof["op_shape"] = r.get("ops") == [["read_object", "reads1", true, null]]
	proof["mapper_null"] = r.get("ops")[0][3] == null
	proof["completed"] = r.get("completed") == true
	proof["box_true"] = r.get("ops")[0][2] == true
	proof["box_false"] = state.source_type_io_read_object_boxed_state("reads1", false, 1).get("ops") == [["read_object", "reads1", false, null]]
	proof["null_result_kept"] = state.source_type_io_read_object_boxed_state("reads1", true, null).get("result") == null
	proof["single_op"] = r.get("ops").size() == 1
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadObjectBoxedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
