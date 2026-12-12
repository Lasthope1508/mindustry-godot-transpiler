extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.QuadMarker.setPos(int, double, double) (N2721, core/src/mindustry/game/MapObjectives.java)
	var verts: Array = []
	for i in 24:
		verts.append(float(i))
	var base: Dictionary = {"vertices": verts}
	var v0: Array = state.source_map_objectives_quad_marker_set_pos_state(base, 0, 2.0, 3.0).get("marker").get("vertices")
	proof["map_objectives_quad_marker_set_pos_vertex0"] = v0[0] == 16.0 and v0[1] == 24.0 and v0[2] == 2.0
	var v3: Array = state.source_map_objectives_quad_marker_set_pos_state(base, 3, 1.0, 1.0).get("marker").get("vertices")
	proof["map_objectives_quad_marker_set_pos_vertex3"] = v3[18] == 8.0 and v3[19] == 8.0 and v3[0] == 0.0
	proof["map_objectives_quad_marker_set_pos_index4_noop"] = state.source_map_objectives_quad_marker_set_pos_state(base, 4, 9.0, 9.0).get("marker").get("vertices") == verts
	proof["map_objectives_quad_marker_set_pos_index_negative_noop"] = state.source_map_objectives_quad_marker_set_pos_state(base, -1, 9.0, 9.0).get("marker").get("vertices") == verts
	var nanx: Array = state.source_map_objectives_quad_marker_set_pos_state(base, 1, NAN, 2.0).get("marker").get("vertices")
	proof["map_objectives_quad_marker_set_pos_nan_x_y_only"] = nanx[6] == 6.0 and nanx[7] == 16.0
	var nany: Array = state.source_map_objectives_quad_marker_set_pos_state(base, 1, 2.0, NAN).get("marker").get("vertices")
	proof["map_objectives_quad_marker_set_pos_nan_y_x_only"] = nany[6] == 16.0 and nany[7] == 7.0
	var frac: Array = state.source_map_objectives_quad_marker_set_pos_state(base, 0, 0.5, -1.5).get("marker").get("vertices")
	proof["map_objectives_quad_marker_set_pos_fractional_tiles"] = frac[0] == 4.0 and frac[1] == -12.0
	proof["map_objectives_quad_marker_set_pos_input_untouched"] = base.get("vertices")[0] == 0.0 and base.get("vertices")[18] == 18.0
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesQuadMarkerSetPosProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
