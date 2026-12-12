extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var verts: Array = []
	for k in 24:
		verts.append(float(k))
	var base: Dictionary = {"vertices": verts}
	var bits := PackedByteArray()
	bits.resize(8)
	bits.encode_u32(0, 0xFF0000FF)
	var packed: float = bits.decode_double(0)
	var expect := PackedByteArray()
	expect.resize(4)
	expect.encode_u32(0, 0xFE0000FF)
	var expect_col: float = expect.decode_float(0)
	var r: Array = state.source_map_objectives_quad_marker_set_color_state(base, 1, packed).get("marker").get("vertices")
	proof["set_color_vertex_slot"] = r[8] == expect_col
	proof["set_color_other_vertices_untouched"] = r[2] == 2.0 and r[14] == 14.0 and r[20] == 20.0 and r[7] == 7.0
	proof["set_color_index_negative_noop"] = state.source_map_objectives_quad_marker_set_color_state(base, -1, packed).get("marker").get("vertices") == verts
	proof["set_color_index_four_noop"] = state.source_map_objectives_quad_marker_set_color_state(base, 4, packed).get("marker").get("vertices") == verts
	proof["set_color_last_vertex"] = state.source_map_objectives_quad_marker_set_color_state(base, 3, packed).get("marker").get("vertices")[20] == expect_col
	proof["set_color_alpha_masked"] = expect_col != 0.0 and r[8] == expect_col
	proof["set_color_input_untouched"] = base.get("vertices") == verts
	var nanr: Array = state.source_map_objectives_quad_marker_set_color_state(base, 0, NAN).get("marker").get("vertices")
	proof["set_color_no_nan_guard"] = nanr[2] != 2.0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesQuadMarkerSetColorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
