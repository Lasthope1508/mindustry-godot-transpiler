extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.setGenerating(boolean) (N2690): core/src/mindustry/core/World.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	proof["set_generating_true"] = state.source_world_set_generating_state(true).get("generating") == true
	proof["set_generating_false"] = state.source_world_set_generating_state(false).get("generating") == false
	proof["set_generating_bool_type_true"] = typeof(state.source_world_set_generating_state(true).get("generating")) == TYPE_BOOL
	proof["set_generating_bool_type_false"] = typeof(state.source_world_set_generating_state(false).get("generating")) == TYPE_BOOL
	proof["set_generating_idempotent_true"] = state.source_world_set_generating_state(state.source_world_set_generating_state(true).get("generating")).get("generating") == true
	proof["set_generating_idempotent_false"] = state.source_world_set_generating_state(state.source_world_set_generating_state(false).get("generating")).get("generating") == false
	proof["set_generating_not_int"] = typeof(state.source_world_set_generating_state(true).get("generating")) != TYPE_INT
	proof["set_generating_one_key"] = state.source_world_set_generating_state(true).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldSetGeneratingProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
