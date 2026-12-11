extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.registerLegacyMarker(String, Prov<? extends ObjectiveMarker>) (N2706, core/src/mindustry/game/MapObjectives.java)
	var r: Dictionary = state.source_map_objectives_register_legacy_marker_state("Minimap", "PointMarker", {})
	proof["register_legacy_marker_map_both_keys"] = r.get("marker_name_to_type") == {"Minimap": "PointMarker", "minimap": "PointMarker"}
	proof["register_legacy_marker_class_tags"] = r.get("class_tags") == [["minimap", "PointMarker"], ["Minimap", "PointMarker"]]
	var kept: Dictionary = state.source_map_objectives_register_legacy_marker_state("Minimap", "PointMarker", {"point": "PointMarker"})
	proof["register_legacy_marker_preserves_existing"] = kept.get("marker_name_to_type").size() == 3 and kept.get("marker_name_to_type").get("point") == "PointMarker"
	var over: Dictionary = state.source_map_objectives_register_legacy_marker_state("Minimap", "ShapeMarker", r.get("marker_name_to_type"))
	proof["register_legacy_marker_overwrites"] = over.get("marker_name_to_type") == {"Minimap": "ShapeMarker", "minimap": "ShapeMarker"}
	proof["register_legacy_marker_lowercase_single_key"] = state.source_map_objectives_register_legacy_marker_state("minimap", "PointMarker", {}).get("marker_name_to_type").size() == 1
	proof["register_legacy_marker_camelize_spaces"] = state.source_map_objectives_register_legacy_marker_state("Mini Map", "PointMarker", {}).get("class_tags")[0][0] == "miniMap"
	proof["register_legacy_marker_input_untouched"] = r.get("marker_name_to_type").size() == 2
	proof["register_legacy_marker_deterministic"] = state.source_map_objectives_register_legacy_marker_state("Minimap", "PointMarker", {}).get("class_tags") == r.get("class_tags")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesRegisterLegacyMarkerProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
