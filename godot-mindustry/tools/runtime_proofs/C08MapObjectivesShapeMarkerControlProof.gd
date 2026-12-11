extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.ShapeMarker.control(LMarkerControl, double, double, double) (N2707, core/src/mindustry/game/MapObjectives.java)
	var base: Dictionary = {"world": true, "minimap": false, "autoscale": false, "draw_layer": 1.5, "pos_x": 0.0, "pos_y": 0.0, "radius": 8.0, "stroke": 1.0, "outline": true, "rotation": 0.0, "color": {"r": 1.0, "g": 0.0, "b": 0.0, "a": 1.0}, "sides": 4, "start_angle": 0.0, "end_angle": 360.0, "fill": false}
	var arc: Dictionary = state.source_map_objectives_shape_marker_control_state(base, "arc", 30.0, 90.0, NAN).get("marker")
	var shape: Dictionary = state.source_map_objectives_shape_marker_control_state(base, "shape", 6.0, 1.0, 0.0).get("marker")
	proof["map_objectives_shape_marker_control_radius_stroke"] = state.source_map_objectives_shape_marker_control_state(base, "radius", 3.0, NAN, NAN).get("marker").get("radius") == 3.0 and state.source_map_objectives_shape_marker_control_state(base, "stroke", 2.0, NAN, NAN).get("marker").get("stroke") == 2.0
	proof["map_objectives_shape_marker_control_outline_p1"] = state.source_map_objectives_shape_marker_control_state(base, "outline", 0.0, NAN, NAN).get("marker").get("outline") == false
	proof["map_objectives_shape_marker_control_arc"] = arc.get("start_angle") == 30.0 and arc.get("end_angle") == 90.0
	proof["map_objectives_shape_marker_control_shape_fill_outline"] = shape.get("sides") == 6 and shape.get("fill") == true and shape.get("outline") == false
	proof["map_objectives_shape_marker_control_nan_p2_keeps_end"] = state.source_map_objectives_shape_marker_control_state(base, "arc", 10.0, NAN, NAN).get("marker").get("end_angle") == 360.0
	proof["map_objectives_shape_marker_control_nan_p3_keeps_outline"] = state.source_map_objectives_shape_marker_control_state(base, "shape", 5.0, NAN, NAN).get("marker").get("outline") == true
	proof["map_objectives_shape_marker_control_rotation"] = state.source_map_objectives_shape_marker_control_state(base, "rotation", -45.0, NAN, NAN).get("marker").get("rotation") == -45.0
	proof["map_objectives_shape_marker_control_super_world"] = state.source_map_objectives_shape_marker_control_state(base, "world", 0.0, NAN, NAN).get("marker").get("world") == false
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesShapeMarkerControlProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
