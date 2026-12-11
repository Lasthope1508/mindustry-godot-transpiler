extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.PointMarker.control(LMarkerControl, double, double, double) (N2707, core/src/mindustry/game/MapObjectives.java)
	var base: Dictionary = {"world": true, "minimap": false, "autoscale": false, "draw_layer": 1.5, "pos_x": 0.0, "pos_y": 0.0, "radius": 5.0, "stroke": 11.0, "color": {"r": 1.0, "g": 0.0, "b": 0.0, "a": 1.0}}
	var bytes := PackedByteArray()
	bytes.resize(8)
	bytes.encode_u32(0, 0x00FF0080)
	bytes.encode_u32(4, 0x3FF00000)
	var color_value: float = bytes.decode_double(0)
	var colored: Dictionary = state.source_map_objectives_point_marker_control_state(base, "color", color_value, NAN, NAN).get("marker").get("color")
	proof["map_objectives_point_marker_control_radius"] = state.source_map_objectives_point_marker_control_state(base, "radius", 9.5, NAN, NAN).get("marker").get("radius") == 9.5
	proof["map_objectives_point_marker_control_stroke"] = state.source_map_objectives_point_marker_control_state(base, "stroke", 0.1, NAN, NAN).get("marker").get("stroke") == PackedFloat32Array([0.1])[0]
	proof["map_objectives_point_marker_control_color_from_double"] = colored.get("r") == 0.0 and colored.get("g") == 1.0 and colored.get("b") == 0.0 and colored.get("a") == PackedFloat32Array([128.0 / 255.0])[0]
	proof["map_objectives_point_marker_control_nan_noop"] = state.source_map_objectives_point_marker_control_state(base, "radius", NAN, NAN, NAN).get("marker") == base
	proof["map_objectives_point_marker_control_super_minimap"] = state.source_map_objectives_point_marker_control_state(base, "minimap", 1.0, NAN, NAN).get("marker").get("minimap") == true
	proof["map_objectives_point_marker_control_super_pos"] = state.source_map_objectives_point_marker_control_state(base, "pos", 0.5, NAN, NAN).get("marker").get("pos_x") == 4.0
	proof["map_objectives_point_marker_control_unknown_type"] = state.source_map_objectives_point_marker_control_state(base, "shape", 9.0, NAN, NAN).get("marker") == base
	proof["map_objectives_point_marker_control_input_untouched"] = base.get("radius") == 5.0 and base.get("color").get("r") == 1.0
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesPointMarkerControlProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
