extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.Context.begin() (N2737, core/src/mindustry/core/World.java)
	var r: Dictionary = state.source_world_context_begin_state()
	var sibling: Dictionary = state.source_world_begin_map_load_state()
	proof["world_context_begin_delegate"] = r.get("delegate") == "begin_map_load"
	proof["world_context_begin_generating"] = r.get("generating") == true
	proof["world_context_begin_event"] = r.get("event") == "WorldLoadBeginEvent"
	proof["world_context_begin_matches_sibling"] = r.get("generating") == sibling.get("generating") and r.get("event") == sibling.get("event")
	proof["world_context_begin_shape"] = r.keys() == ["delegate", "generating", "event"]
	proof["world_context_begin_generating_bool"] = typeof(r.get("generating")) == TYPE_BOOL
	proof["world_context_begin_repeat"] = state.source_world_context_begin_state() == r
	proof["world_context_begin_not_end"] = r.get("delegate") != "end_map_load"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldContextBeginProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
