extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NetClient.completeObjective(int) (N2700): core/src/mindustry/core/NetClient.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var obj_a: Dictionary = {"name": "a"}
	var objs: Array = [obj_a, null]
	var r: Dictionary = state.source_net_client_complete_objective_state(objs, 0)
	proof["done_called_in_bounds"] = r.get("done_called") == true
	proof["objective_identity"] = is_same(r.get("objective"), obj_a)
	proof["negative_index_no_done"] = state.source_net_client_complete_objective_state(objs, -1).get("done_called") == false
	proof["oob_index_no_done"] = state.source_net_client_complete_objective_state(objs, 2).get("done_called") == false
	proof["null_entry_no_done"] = state.source_net_client_complete_objective_state(objs, 1).get("done_called") == false
	proof["null_objective_returned"] = state.source_net_client_complete_objective_state(objs, 5).get("objective") == null
	proof["objectives_kept"] = objs.size() == 2 and is_same(objs[0], obj_a)
	proof["two_keys"] = r.size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientCompleteObjectiveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
