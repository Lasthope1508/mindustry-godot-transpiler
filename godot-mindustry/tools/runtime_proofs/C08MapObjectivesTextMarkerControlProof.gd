extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.TextMarker.control(LMarkerControl, double, double, double) (N2707, core/src/mindustry/game/MapObjectives.java)
	var base: Dictionary = {"world": true, "minimap": false, "autoscale": false, "draw_layer": 1.5, "pos_x": 0.0, "pos_y": 0.0, "font_size": 1.0, "text_align": 8, "line_align": 8, "flags": 3}
	proof["map_objectives_text_marker_control_font_size"] = state.source_map_objectives_text_marker_control_state(base, "fontSize", 0.5, NAN, NAN).get("marker").get("font_size") == 0.5
	proof["map_objectives_text_marker_control_text_align"] = state.source_map_objectives_text_marker_control_state(base, "textAlign", 4.9, NAN, NAN).get("marker").get("text_align") == 4
	proof["map_objectives_text_marker_control_line_align"] = state.source_map_objectives_text_marker_control_state(base, "lineAlign", -1.9, NAN, NAN).get("marker").get("line_align") == -1
	proof["map_objectives_text_marker_control_outline_flag"] = state.source_map_objectives_text_marker_control_state(base, "outline", 0.0, NAN, NAN).get("marker").get("flags") == 1
	proof["map_objectives_text_marker_control_label_flags_p2"] = state.source_map_objectives_text_marker_control_state(base, "labelFlags", 1.0, 0.0, NAN).get("marker").get("flags") == 1
	proof["map_objectives_text_marker_control_nan_p1_p2_still_applies"] = state.source_map_objectives_text_marker_control_state(base, "labelFlags", NAN, 0.0, NAN).get("marker").get("flags") == 1
	proof["map_objectives_text_marker_control_super_pos"] = state.source_map_objectives_text_marker_control_state(base, "pos", NAN, 2.0, NAN).get("marker").get("pos_y") == 16.0
	proof["map_objectives_text_marker_control_input_untouched"] = base.get("flags") == 3 and base.get("font_size") == 1.0
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesTextMarkerControlProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
