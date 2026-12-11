extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.ShapeTextMarker.control(LMarkerControl, double, double, double) (N2707, core/src/mindustry/game/MapObjectives.java)
	var base: Dictionary = {"world": true, "minimap": false, "autoscale": false, "draw_layer": 1.5, "pos_x": 0.0, "pos_y": 0.0, "font_size": 1.0, "text_height": 7.0, "text_align": 8, "line_align": 8, "flags": 3, "radius": 6.0, "rotation": 0.0, "color": {"r": 1.0, "g": 0.0, "b": 0.0, "a": 1.0}, "sides": 4}
	var bytes := PackedByteArray()
	bytes.resize(8)
	bytes.encode_u32(0, 0xFF800040)
	bytes.encode_u32(4, 0x3FF00000)
	var color_value: float = bytes.decode_double(0)
	var colored: Dictionary = state.source_map_objectives_shape_text_marker_control_state(base, "color", color_value, NAN, NAN).get("marker").get("color")
	proof["map_objectives_shape_text_marker_control_font_size"] = state.source_map_objectives_shape_text_marker_control_state(base, "fontSize", 2.5, NAN, NAN).get("marker").get("font_size") == 2.5
	proof["map_objectives_shape_text_marker_control_text_height"] = state.source_map_objectives_shape_text_marker_control_state(base, "textHeight", -3.0, NAN, NAN).get("marker").get("text_height") == -3.0
	proof["map_objectives_shape_text_marker_control_align_int_cast"] = state.source_map_objectives_shape_text_marker_control_state(base, "textAlign", -3.7, NAN, NAN).get("marker").get("text_align") == -3
	proof["map_objectives_shape_text_marker_control_outline_flag"] = state.source_map_objectives_shape_text_marker_control_state(base, "outline", 0.0, NAN, NAN).get("marker").get("flags") == 1
	proof["map_objectives_shape_text_marker_control_label_flags"] = state.source_map_objectives_shape_text_marker_control_state(base, "labelFlags", 0.0, 0.0, NAN).get("marker").get("flags") == 0
	proof["map_objectives_shape_text_marker_control_color_from_double"] = colored.get("r") == 1.0 and colored.get("g") == PackedFloat32Array([128.0 / 255.0])[0] and colored.get("b") == 0.0 and colored.get("a") == PackedFloat32Array([64.0 / 255.0])[0]
	proof["map_objectives_shape_text_marker_control_shape_sides"] = state.source_map_objectives_shape_text_marker_control_state(base, "shape", 7.9, NAN, NAN).get("marker").get("sides") == 7
	proof["map_objectives_shape_text_marker_control_super_pos"] = state.source_map_objectives_shape_text_marker_control_state(base, "pos", 1.0, 2.0, NAN).get("marker").get("pos_y") == 16.0
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesShapeTextMarkerControlProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
