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
	var region: Dictionary = {"u": 0.25, "u2": 0.75, "v": 0.1, "v2": 0.9, "clamp_u": true, "clamp_v": true}
	var r: Array = state.source_map_objectives_quad_marker_set_uv_state(base, 1, 0.5, 0.5, false, region).get("marker").get("vertices")
	proof["set_uv_region_map"] = absf(r[9] - 0.5) < 0.00001 and absf(r[10] - 0.5) < 0.00001 and r[3] == 3.0
	proof["set_uv_headless_noop"] = state.source_map_objectives_quad_marker_set_uv_state(base, 1, 0.5, 0.5, true, region).get("marker").get("vertices") == verts
	var clamped: Array = state.source_map_objectives_quad_marker_set_uv_state(base, 0, 2.0, 0.0, false, region).get("marker").get("vertices")
	proof["set_uv_clamp"] = absf(clamped[3] - 0.75) < 0.00001 and absf(clamped[4] - 0.9) < 0.00001
	var repeat_region: Dictionary = {"u": 0.25, "u2": 0.75, "v": 0.1, "v2": 0.9, "clamp_u": false, "clamp_v": false}
	var repeated: Array = state.source_map_objectives_quad_marker_set_uv_state(base, 0, 2.0, 0.0, false, repeat_region).get("marker").get("vertices")
	proof["set_uv_repeat_no_clamp"] = absf(repeated[3] - 1.25) < 0.00001
	var nan_u: Array = state.source_map_objectives_quad_marker_set_uv_state(base, 2, NAN, 0.5, false, region).get("marker").get("vertices")
	proof["set_uv_nan_u_skipped"] = nan_u[15] == 15.0 and absf(nan_u[16] - 0.5) < 0.00001
	var nan_v: Array = state.source_map_objectives_quad_marker_set_uv_state(base, 2, 0.5, NAN, false, region).get("marker").get("vertices")
	proof["set_uv_nan_v_skipped"] = absf(nan_v[15] - 0.5) < 0.00001 and nan_v[16] == 16.0
	proof["set_uv_index_guard"] = state.source_map_objectives_quad_marker_set_uv_state(base, 4, 0.5, 0.5, false, region).get("marker").get("vertices") == verts and state.source_map_objectives_quad_marker_set_uv_state(base, -1, 0.5, 0.5, false, region).get("marker").get("vertices") == verts
	proof["set_uv_input_untouched"] = base.get("vertices") == verts

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesQuadMarkerSetUvProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
