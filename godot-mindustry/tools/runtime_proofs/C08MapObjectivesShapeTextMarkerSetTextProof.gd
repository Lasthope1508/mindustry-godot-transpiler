extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.ShapeTextMarker.setText(String, boolean) (N2721, core/src/mindustry/game/MapObjectives.java)
	var base: Dictionary = {"text": "old", "fetched_text": "oldf", "font_size": 2.0}
	proof["map_objectives_shape_text_marker_set_text_fetch_true"] = state.source_map_objectives_shape_text_marker_set_text_state(base, "@key", true, "localized").get("marker") == {"text": "@key", "fetched_text": "localized", "font_size": 2.0}
	proof["map_objectives_shape_text_marker_set_text_fetch_false"] = state.source_map_objectives_shape_text_marker_set_text_state(base, "plain", false, "ignored").get("marker").get("fetched_text") == "plain"
	proof["map_objectives_shape_text_marker_set_text_null_no_fetch"] = state.source_map_objectives_shape_text_marker_set_text_state(base, null, false, "ignored").get("marker").get("text") == null and state.source_map_objectives_shape_text_marker_set_text_state(base, null, false, "ignored").get("marker").get("fetched_text") == null
	proof["map_objectives_shape_text_marker_set_text_null_fetch"] = state.source_map_objectives_shape_text_marker_set_text_state(base, null, true, "").get("marker").get("fetched_text") == ""
	proof["map_objectives_shape_text_marker_set_text_empty_text"] = state.source_map_objectives_shape_text_marker_set_text_state(base, "", false, "ignored").get("marker").get("fetched_text") == ""
	proof["map_objectives_shape_text_marker_set_text_no_fetch_ignores_precomputed"] = state.source_map_objectives_shape_text_marker_set_text_state(base, "abc", false, "xyz").get("marker").get("fetched_text") == "abc"
	proof["map_objectives_shape_text_marker_set_text_preserves_other_fields"] = state.source_map_objectives_shape_text_marker_set_text_state(base, "abc", true, "xyz").get("marker").get("font_size") == 2.0
	proof["map_objectives_shape_text_marker_set_text_input_untouched"] = base.get("text") == "old" and base.get("fetched_text") == "oldf"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesShapeTextMarkerSetTextProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
