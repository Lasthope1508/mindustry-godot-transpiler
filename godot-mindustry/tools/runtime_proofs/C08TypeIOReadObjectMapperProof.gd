extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_type_io_read_object_mapper_state("reads1", true, "mapper1", "obj")
	proof["result_returned"] = r.get("result") == "obj"
	proof["op_shape"] = r.get("ops") == [["read_object", "reads1", true, "mapper1", false]]
	proof["safe_false"] = r.get("ops")[0][4] == false
	proof["completed"] = r.get("completed") == true
	proof["mapper_verbatim"] = r.get("ops")[0][3] == "mapper1"
	proof["mapper_null"] = state.source_type_io_read_object_mapper_state("reads1", false, null, 1).get("ops") == [["read_object", "reads1", false, null, false]]
	proof["box_false"] = state.source_type_io_read_object_mapper_state("reads1", false, "m", 1).get("ops")[0][2] == false
	proof["single_op"] = r.get("ops").size() == 1
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadObjectMapperProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
