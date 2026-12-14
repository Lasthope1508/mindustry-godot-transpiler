extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_schematics_load_sync_state()
	proof["schematics_load_sync_ops"] = r.get("ops") == [["load"]]
	proof["schematics_load_sync_single_op"] = r.get("ops", []).size() == 1
	proof["schematics_load_sync_op_name"] = r.get("ops", [[]])[0][0] == "load"
	var r2: Dictionary = state.source_schematics_load_sync_state()
	proof["schematics_load_sync_repeatable"] = r2.get("ops") == r.get("ops")
	proof["schematics_load_sync_no_extra_keys"] = r.keys() == ["ops"]
	proof["schematics_load_sync_op_is_array"] = typeof(r.get("ops", [null])[0]) == TYPE_ARRAY
	proof["schematics_load_sync_op_len"] = r.get("ops", [[]])[0].size() == 1
	proof["schematics_load_sync_not_empty"] = not r.get("ops", []).is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsLoadSyncProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
