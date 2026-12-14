extends Node

const state := preload("res://src/game/SourceScriptsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_scripts_dispose_state()
	proof["scripts_dispose_ops"] = r.get("ops") == [["context_exit"]]
	proof["scripts_dispose_single_op"] = r.get("ops", []).size() == 1
	proof["scripts_dispose_op_name"] = r.get("ops", [[]])[0][0] == "context_exit"
	var r2: Dictionary = state.source_scripts_dispose_state()
	proof["scripts_dispose_repeatable"] = r2.get("ops") == r.get("ops")
	proof["scripts_dispose_no_extra_keys"] = r.keys() == ["ops"]
	proof["scripts_dispose_op_is_array"] = typeof(r.get("ops", [null])[0]) == TYPE_ARRAY
	proof["scripts_dispose_op_len"] = r.get("ops", [[]])[0].size() == 1
	proof["scripts_dispose_not_empty"] = not r.get("ops", []).is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ScriptsDisposeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
