extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.PosMarker.control(LMarkerControl, double, double, double) (N2707, core/src/mindustry/game/MapObjectives.java)
	var base: Dictionary = {"world": true, "minimap": false, "autoscale": false, "draw_layer": 1.5, "pos_x": 0.0, "pos_y": 0.0}
	var moved: Dictionary = state.source_map_objectives_pos_marker_control_state(base, "pos", 2.5, -1.25, NAN).get("marker")
	proof["map_objectives_pos_marker_control_pos_tilesize"] = moved.get("pos_x") == 20.0 and moved.get("pos_y") == -10.0
	proof["map_objectives_pos_marker_control_super_world"] = state.source_map_objectives_pos_marker_control_state(base, "world", 0.0, NAN, NAN).get("marker").get("world") == false
	proof["map_objectives_pos_marker_control_nan_p1_p2_sets_y"] = state.source_map_objectives_pos_marker_control_state(base, "pos", NAN, 3.0, NAN).get("marker").get("pos_y") == 24.0
	proof["map_objectives_pos_marker_control_nan_p1_keeps_x"] = state.source_map_objectives_pos_marker_control_state(base, "pos", NAN, 3.0, NAN).get("marker").get("pos_x") == 0.0
	proof["map_objectives_pos_marker_control_nan_p2_keeps_y"] = state.source_map_objectives_pos_marker_control_state(base, "pos", 1.0, NAN, NAN).get("marker").get("pos_y") == 0.0
	proof["map_objectives_pos_marker_control_non_pos_type"] = state.source_map_objectives_pos_marker_control_state(base, "radius", 5.0, 6.0, NAN).get("marker").get("pos_x") == 0.0
	proof["map_objectives_pos_marker_control_input_untouched"] = base.get("pos_x") == 0.0 and base.get("pos_y") == 0.0
	proof["map_objectives_pos_marker_control_deterministic"] = state.source_map_objectives_pos_marker_control_state(base, "pos", 2.5, -1.25, NAN).get("marker") == moved
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesPosMarkerControlProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
