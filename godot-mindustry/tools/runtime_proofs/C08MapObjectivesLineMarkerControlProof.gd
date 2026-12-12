extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.LineMarker.control(LMarkerControl, double, double, double) (N2721, core/src/mindustry/game/MapObjectives.java)
	var base: Dictionary = {"world": true, "minimap": false, "autoscale": false, "draw_layer": 1.5, "pos_x": 0.0, "pos_y": 0.0, "end_pos_x": 8.0, "end_pos_y": 8.0, "stroke": 1.0, "outline": true, "color1": {"r": 1.0, "g": 0.0, "b": 0.0, "a": 1.0}, "color2": {"r": 0.0, "g": 1.0, "b": 0.0, "a": 1.0}}
	var bits := PackedByteArray()
	bits.resize(8)
	bits.encode_u32(0, 0xFF800040)
	var packed: float = bits.decode_double(0)
	var endpos: Dictionary = state.source_map_objectives_line_marker_control_state(base, "endPos", 2.0, 3.0, NAN).get("marker")
	proof["map_objectives_line_marker_control_end_pos"] = endpos.get("end_pos_x") == 16.0 and endpos.get("end_pos_y") == 24.0
	proof["map_objectives_line_marker_control_stroke_outline"] = state.source_map_objectives_line_marker_control_state(base, "stroke", 2.5, NAN, NAN).get("marker").get("stroke") == 2.5 and state.source_map_objectives_line_marker_control_state(base, "outline", 0.0, NAN, NAN).get("marker").get("outline") == false and state.source_map_objectives_line_marker_control_state(base, "outline", 0.0000001, NAN, NAN).get("marker").get("outline") == false
	var colored: Dictionary = state.source_map_objectives_line_marker_control_state(base, "color", packed, NAN, NAN).get("marker")
	proof["map_objectives_line_marker_control_color_sets_both"] = colored.get("color1") == colored.get("color2") and colored.get("color1").get("r") == 1.0 and colored.get("color1").get("b") == 0.0 and absf(colored.get("color1").get("g") - 128.0 / 255.0) < 0.00001 and absf(colored.get("color1").get("a") - 64.0 / 255.0) < 0.00001
	var posi: Dictionary = state.source_map_objectives_line_marker_control_state(base, "posi", 1.0, 4.0, 5.0).get("marker")
	proof["map_objectives_line_marker_control_posi_end"] = posi.get("end_pos_x") == 32.0 and posi.get("end_pos_y") == 40.0 and posi.get("pos_x") == 0.0
	var discarded: Dictionary = state.source_map_objectives_line_marker_control_state(base, "posi", 7.0, 4.0, 5.0).get("marker")
	proof["map_objectives_line_marker_control_posi_discarded"] = discarded.get("pos_x") == 0.0 and discarded.get("end_pos_x") == 8.0 and discarded.get("end_pos_y") == 8.0
	var colori: Dictionary = state.source_map_objectives_line_marker_control_state(base, "colori", 0.0, packed, NAN).get("marker")
	proof["map_objectives_line_marker_control_colori_first"] = colori.get("color1").get("r") == 1.0 and colori.get("color2").get("g") == 1.0
	proof["map_objectives_line_marker_control_nan_p1_p2_end_y"] = state.source_map_objectives_line_marker_control_state(base, "endPos", NAN, 6.0, NAN).get("marker").get("end_pos_y") == 48.0 and state.source_map_objectives_line_marker_control_state(base, "endPos", NAN, 6.0, NAN).get("marker").get("end_pos_x") == 8.0
	proof["map_objectives_line_marker_control_super_pos_input_untouched"] = state.source_map_objectives_line_marker_control_state(base, "pos", 1.0, 2.0, NAN).get("marker").get("pos_x") == 8.0 and base.get("end_pos_x") == 8.0 and base.get("stroke") == 1.0
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesLineMarkerControlProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
