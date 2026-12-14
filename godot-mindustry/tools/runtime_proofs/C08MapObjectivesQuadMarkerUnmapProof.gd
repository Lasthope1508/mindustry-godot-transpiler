extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	proof["equal_returns_x"] = state.source_map_objectives_quad_marker_unmap_state(0.375, 0.5, 0.5).get("value") == 0.375
	proof["eps_returns_x"] = state.source_map_objectives_quad_marker_unmap_state(0.375, 0.5, 0.5000005).get("value") == 0.375
	proof["normal_value"] = state.source_map_objectives_quad_marker_unmap_state(0.375, 0.25, 0.75).get("value") == 0.25
	proof["boundary_eps"] = state.source_map_objectives_quad_marker_unmap_state(2.0, 0.0, 0.000001).get("equal") == true
	proof["nan_propagates"] = is_nan(state.source_map_objectives_quad_marker_unmap_state(NAN, 0.0, 1.0).get("value"))
	proof["reversed_range"] = state.source_map_objectives_quad_marker_unmap_state(0.375, 0.75, 0.25).get("value") == 0.75
	proof["equal_flag"] = state.source_map_objectives_quad_marker_unmap_state(0.0, 1.0, 1.0).get("equal") == true
	proof["not_equal_flag"] = state.source_map_objectives_quad_marker_unmap_state(0.0, 1.0, 2.0).get("equal") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesQuadMarkerUnmapProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
