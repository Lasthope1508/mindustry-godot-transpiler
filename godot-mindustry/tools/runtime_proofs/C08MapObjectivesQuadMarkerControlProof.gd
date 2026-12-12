extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.QuadMarker.control(LMarkerControl, double, double, double) (N2721, core/src/mindustry/game/MapObjectives.java)
	var verts: Array = []
	for i in 24:
		verts.append(float(i))
	var base: Dictionary = {"world": true, "minimap": false, "autoscale": false, "draw_layer": 1.5, "vertices": verts}
	var region: Dictionary = {"u": 0.25, "u2": 0.75, "v": 0.1, "v2": 0.9, "clamp_u": true, "clamp_v": true}
	var bits := PackedByteArray()
	bits.resize(8)
	bits.encode_u32(0, 0xFF0000FF)
	var packed: float = bits.decode_double(0)
	var expect := PackedByteArray()
	expect.resize(4)
	expect.encode_u32(0, 0xFE0000FF)
	var expect_col: float = expect.decode_float(0)
	var colored: Array = state.source_map_objectives_quad_marker_control_state(base, "color", packed, NAN, NAN, false, region).get("marker").get("vertices")
	proof["map_objectives_quad_marker_control_color_all_vertices"] = colored[2] == expect_col and colored[8] == expect_col and colored[14] == expect_col and colored[20] == expect_col and colored[0] == 0.0
	var pos: Array = state.source_map_objectives_quad_marker_control_state(base, "pos", 2.0, 5.0, NAN, false, region).get("marker").get("vertices")
	proof["map_objectives_quad_marker_control_pos_y_uses_p1_bug"] = pos[0] == 16.0 and pos[1] == 16.0
	var pos_nan: Array = state.source_map_objectives_quad_marker_control_state(base, "pos", NAN, 5.0, NAN, false, region).get("marker").get("vertices")
	proof["map_objectives_quad_marker_control_pos_nan_p1_writes_nan"] = pos_nan[0] == 0.0 and is_nan(pos_nan[1])
	var posi: Array = state.source_map_objectives_quad_marker_control_state(base, "posi", 2.0, 3.0, 4.0, false, region).get("marker").get("vertices")
	proof["map_objectives_quad_marker_control_posi_vertex"] = posi[12] == 24.0 and posi[13] == 32.0 and posi[0] == 0.0
	var uv_headless: Array = state.source_map_objectives_quad_marker_control_state(base, "uvi", 1.0, 0.5, 0.5, true, region).get("marker").get("vertices")
	proof["map_objectives_quad_marker_control_uvi_headless_noop"] = uv_headless[9] == 9.0 and uv_headless[10] == 10.0
	var uv: Array = state.source_map_objectives_quad_marker_control_state(base, "uvi", 1.0, 2.0, 0.0, false, region).get("marker").get("vertices")
	proof["map_objectives_quad_marker_control_uvi_region_map_clamp"] = absf(uv[9] - 0.75) < 0.00001 and absf(uv[10] - 0.9) < 0.00001
	var colori: Array = state.source_map_objectives_quad_marker_control_state(base, "colori", 1.0, packed, NAN, false, region).get("marker").get("vertices")
	proof["map_objectives_quad_marker_control_colori_one_vertex"] = colori[8] == expect_col and colori[2] == 2.0
	proof["map_objectives_quad_marker_control_super_world_input_untouched"] = state.source_map_objectives_quad_marker_control_state(base, "world", 0.0, NAN, NAN, false, region).get("marker").get("world") == false and base.get("vertices")[0] == 0.0 and base.get("world") == true
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesQuadMarkerControlProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
