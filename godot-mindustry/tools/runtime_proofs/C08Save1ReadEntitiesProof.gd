extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_save1_read_entities_state("", "")
	proof["delegates_to_legacy_entities"] = r.get("ops") == [["read_legacy_entities"]]
	proof["single_op"] = r.get("ops").size() == 1
	var t: Dictionary = state.source_save1_read_entities_state("read_legacy_entities", "IOException")
	proof["throw_propagates"] = t.get("completed") == false
	proof["throw_error_kept"] = t.get("error") == "IOException"
	proof["completed_true"] = r.get("completed") == true
	proof["error_empty_on_success"] = r.get("error") == ""
	proof["ops_kept_on_throw"] = t.get("ops") == [["read_legacy_entities"]]
	proof["no_extra_ops"] = r.get("ops").size() == 1 and t.get("ops").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08Save1ReadEntitiesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
