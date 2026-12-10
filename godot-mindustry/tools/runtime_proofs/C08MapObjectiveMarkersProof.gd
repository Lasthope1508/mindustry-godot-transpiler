extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.MapObjective.markers(ObjectiveMarker...) (N2680):
	# core/src/mindustry/game/MapObjectives.java:269-272
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var markers: Array = ["marker_a", "marker_b"]
	var result: Dictionary = state.source_map_objectives_map_objective_markers_state(markers, "self_objective")
	proof["markers_assigns_markers"] = result.get("markers") == ["marker_a", "marker_b"]
	proof["markers_returns_self_descriptor"] = result.get("objective") == "self_objective"
	proof["markers_empty_markers"] = state.source_map_objectives_map_objective_markers_state([], "self_objective").get("markers") == []
	proof["markers_order_preserved"] = state.source_map_objectives_map_objective_markers_state(["z_marker", "a_marker", "m_marker"], "self_objective").get("markers") == ["z_marker", "a_marker", "m_marker"]
	markers.append("marker_c")
	proof["markers_aliasing_same_array"] = result.get("markers") == ["marker_a", "marker_b", "marker_c"]
	proof["markers_duplicate_markers_kept"] = state.source_map_objectives_map_objective_markers_state(["marker_a", "marker_a"], "self_objective").get("markers") == ["marker_a", "marker_a"]
	proof["markers_single_marker"] = state.source_map_objectives_map_objective_markers_state(["only_marker"], "self_objective").get("markers") == ["only_marker"]
	proof["markers_two_key_envelope"] = result.size() == 2 and result.has("markers") and result.has("objective")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectiveMarkersProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
