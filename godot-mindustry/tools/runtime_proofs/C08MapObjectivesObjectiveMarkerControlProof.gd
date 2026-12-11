extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.ObjectiveMarker.control(LMarkerControl, double, double, double) (N2707, core/src/mindustry/game/MapObjectives.java)
	var base: Dictionary = {"world": true, "minimap": false, "autoscale": false, "draw_layer": 1.5}
	proof["map_objectives_objective_marker_control_world_off"] = state.source_map_objectives_objective_marker_control_state(base, "world", 0.0, NAN, NAN).get("marker").get("world") == false
	proof["map_objectives_objective_marker_control_epsilon"] = state.source_map_objectives_objective_marker_control_state(base, "minimap", 0.000001, NAN, NAN).get("marker").get("minimap") == false and state.source_map_objectives_objective_marker_control_state(base, "minimap", 0.000002, NAN, NAN).get("marker").get("minimap") == true
	proof["map_objectives_objective_marker_control_autoscale"] = state.source_map_objectives_objective_marker_control_state(base, "autoscale", -1.0, NAN, NAN).get("marker").get("autoscale") == true
	proof["map_objectives_objective_marker_control_draw_layer"] = state.source_map_objectives_objective_marker_control_state(base, "drawLayer", 0.1, NAN, NAN).get("marker").get("draw_layer") == PackedFloat32Array([0.1])[0]
	proof["map_objectives_objective_marker_control_nan_p1_noop"] = state.source_map_objectives_objective_marker_control_state(base, "world", NAN, 1.0, 1.0).get("marker") == base
	proof["map_objectives_objective_marker_control_unknown_type"] = state.source_map_objectives_objective_marker_control_state(base, "pos", 1.0, 2.0, 3.0).get("marker") == base
	proof["map_objectives_objective_marker_control_input_untouched"] = base.get("world") == true and base.get("draw_layer") == 1.5
	proof["map_objectives_objective_marker_control_deterministic"] = state.source_map_objectives_objective_marker_control_state(base, "world", 0.0, NAN, NAN).get("marker") == state.source_map_objectives_objective_marker_control_state(base, "world", 0.0, NAN, NAN).get("marker")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesObjectiveMarkerControlProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
