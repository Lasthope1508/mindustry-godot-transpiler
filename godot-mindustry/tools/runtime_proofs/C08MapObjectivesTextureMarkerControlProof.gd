extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.TextureMarker.control(LMarkerControl, double, double, double) (N2721, core/src/mindustry/game/MapObjectives.java)
	var base: Dictionary = {"world": true, "minimap": false, "autoscale": false, "draw_layer": 1.5, "pos_x": 0.0, "pos_y": 0.0, "rotation": 0.0, "width": 16.0, "height": 16.0, "color": {"r": 1.0, "g": 1.0, "b": 1.0, "a": 1.0}}
	var bits := PackedByteArray()
	bits.resize(8)
	bits.encode_u32(0, 0x00FF00FF)
	var packed: float = bits.decode_double(0)
	proof["map_objectives_texture_marker_control_rotation"] = state.source_map_objectives_texture_marker_control_state(base, "rotation", 45.0, NAN, NAN).get("marker").get("rotation") == 45.0
	var sized: Dictionary = state.source_map_objectives_texture_marker_control_state(base, "textureSize", 2.0, 3.0, NAN).get("marker")
	proof["map_objectives_texture_marker_control_texture_size"] = sized.get("width") == 16.0 and sized.get("height") == 24.0
	var half: Dictionary = state.source_map_objectives_texture_marker_control_state(base, "textureSize", NAN, 3.0, NAN).get("marker")
	proof["map_objectives_texture_marker_control_texture_size_nan_p1"] = half.get("width") == 16.0 and half.get("height") == 24.0
	var colored: Dictionary = state.source_map_objectives_texture_marker_control_state(base, "color", packed, NAN, NAN).get("marker")
	proof["map_objectives_texture_marker_control_color"] = colored.get("color").get("r") == 0.0 and colored.get("color").get("g") == 1.0 and colored.get("color").get("a") == 1.0
	proof["map_objectives_texture_marker_control_super_pos"] = state.source_map_objectives_texture_marker_control_state(base, "pos", NAN, 2.0, NAN).get("marker").get("pos_y") == 16.0
	proof["map_objectives_texture_marker_control_nan_all_unchanged"] = state.source_map_objectives_texture_marker_control_state(base, "rotation", NAN, NAN, NAN).get("marker") == base
	proof["map_objectives_texture_marker_control_unknown_type"] = state.source_map_objectives_texture_marker_control_state(base, "stroke", 9.0, 9.0, 9.0).get("marker") == base
	proof["map_objectives_texture_marker_control_input_untouched"] = base.get("rotation") == 0.0 and base.get("width") == 16.0
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesTextureMarkerControlProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
