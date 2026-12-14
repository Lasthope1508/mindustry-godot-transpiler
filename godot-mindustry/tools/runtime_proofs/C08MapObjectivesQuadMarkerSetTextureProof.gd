extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var vertices: Array = []
	for i in 4:
		vertices.append_array([0.0, 0.0, 0.0, 0.375, 0.625, 0.0])
	var marker := {"texture_value": "old", "vertices": vertices}
	var lookup := {"u": 0.25, "u2": 0.75, "v": 0.5, "v2": 1.0, "clamp_u": true, "clamp_v": true}
	var old_region := {"u": 0.25, "u2": 0.75, "v": 0.5, "v2": 1.0}
	var first: Dictionary = state.source_map_objectives_quad_marker_set_texture_state(marker, "tex", false, null, true, lookup, old_region)
	proof["first_map_clears"] = first.get("map_region") == false and first.get("first_update") == true
	proof["first_uv_remapped"] = first.get("marker").get("vertices")[3] == 0.4375 and first.get("marker").get("vertices")[4] == 0.6875
	var headless: Dictionary = state.source_map_objectives_quad_marker_set_texture_state(marker, "tex", true, null, true, lookup, old_region)
	proof["headless_unchanged"] = headless.get("marker").get("vertices")[3] == 0.375 and headless.get("calls").is_empty()
	proof["headless_map_kept"] = headless.get("map_region") == true and headless.get("first_update") == false
	var again: Dictionary = state.source_map_objectives_quad_marker_set_texture_state(marker, "tex", false, {"token": "r"}, true, lookup, old_region)
	proof["else_uv_unmapped"] = again.get("marker").get("vertices")[3] == 0.375 and again.get("marker").get("vertices")[4] == 0.625
	proof["else_map_kept"] = again.get("map_region") == true and again.get("first_update") == false
	proof["texture_value_set"] = first.get("marker").get("texture_value") == "tex" and marker.get("texture_value") == "old"
	proof["fetched_is_lookup"] = is_same(first.get("fetched_region"), lookup)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesQuadMarkerSetTextureProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
