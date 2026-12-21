extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var base: Dictionary = {"id": 7}
	var n: Dictionary = state.source_json_io_custom_json_new_instance_state(false, null, "Rules", null, {"fresh": true})
	proof["null_base_super"] = n.get("result") == {"fresh": true} and n.get("ops") == [["super_new_instance", "Rules"]]
	proof["null_base_no_class_check"] = n.get("base_class_evaluated") == false
	var m: Dictionary = state.source_json_io_custom_json_new_instance_state(true, "Other", "Rules", base, {"fresh": true})
	proof["mismatch_super"] = m.get("result") == {"fresh": true}
	proof["mismatch_class_checked"] = m.get("base_class_evaluated") == true
	var r: Dictionary = state.source_json_io_custom_json_new_instance_state(true, "Rules", "Rules", base, {"fresh": true})
	proof["match_returns_base"] = r.get("result") == base
	proof["match_no_super_ops"] = r.get("ops").is_empty()
	proof["completed"] = r.get("completed") == true and n.get("completed") == true
	proof["base_identity"] = is_same(r.get("result"), base)
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOCustomJsonNewInstanceProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
