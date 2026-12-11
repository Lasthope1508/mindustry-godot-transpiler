extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NetClient.clearObjectives() (N2691): core/src/mindustry/core/NetClient.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var objectives: Array = ["obj_a", "obj_b", "obj_c"]
	var alias: Array = objectives
	var cleared: Array = state.source_net_client_clear_objectives_state(objectives).get("objectives")
	proof["clear_objectives_empties"] = cleared.size() == 0
	proof["clear_objectives_identity"] = is_same(cleared, objectives)
	proof["clear_objectives_aliasing"] = alias.size() == 0
	var empty: Array = []
	proof["clear_objectives_empty_stays"] = state.source_net_client_clear_objectives_state(empty).get("objectives").size() == 0
	var single: Array = ["only"]
	proof["clear_objectives_single"] = state.source_net_client_clear_objectives_state(single).get("objectives").is_empty() and single.is_empty()
	proof["clear_objectives_size_zero"] = cleared.is_empty()
	cleared.append("obj_new")
	proof["clear_objectives_reusable"] = objectives == ["obj_new"]
	proof["clear_objectives_one_key"] = state.source_net_client_clear_objectives_state(objectives).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientClearObjectivesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
