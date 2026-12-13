extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.Context.end() (N2737, core/src/mindustry/core/World.java)
	var r: Dictionary = state.source_world_context_end_state()
	proof["world_context_end_delegate"] = r.get("delegate") == "end_map_load"
	proof["world_context_end_shape"] = r.keys() == ["delegate"]
	proof["world_context_end_repeat"] = state.source_world_context_end_state() == r
	proof["world_context_end_not_begin"] = r.get("delegate") != "begin_map_load"
	proof["world_context_end_single_key"] = r.size() == 1
	proof["world_context_end_delegate_string"] = typeof(r.get("delegate")) == TYPE_STRING
	var r2: Dictionary = state.source_world_context_end_state()
	r2["delegate"] = "mutated"
	proof["world_context_end_fresh"] = state.source_world_context_end_state().get("delegate") == "end_map_load"
	proof["world_context_end_name"] = r.get("delegate").begins_with("end_")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldContextEndProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
