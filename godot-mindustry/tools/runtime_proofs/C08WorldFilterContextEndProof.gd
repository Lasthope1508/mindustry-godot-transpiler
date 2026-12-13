extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.FilterContext.end() (N2737, core/src/mindustry/core/World.java)
	var r: Dictionary = state.source_world_filter_context_end_state()
	proof["world_filter_context_end_ops"] = r.get("ops") == ["apply_filters", "super_end"]
	proof["world_filter_context_end_order"] = r.get("ops").find("apply_filters") < r.get("ops").find("super_end")
	proof["world_filter_context_end_delegate"] = r.get("delegate") == "end_map_load"
	proof["world_filter_context_end_shape"] = r.keys() == ["ops", "delegate"]
	proof["world_filter_context_end_repeat"] = state.source_world_filter_context_end_state() == r
	proof["world_filter_context_end_two_ops"] = r.get("ops").size() == 2
	proof["world_filter_context_end_first"] = r.get("ops")[0] == "apply_filters"
	proof["world_filter_context_end_last"] = r.get("ops")[1] == "super_end"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldFilterContextEndProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
