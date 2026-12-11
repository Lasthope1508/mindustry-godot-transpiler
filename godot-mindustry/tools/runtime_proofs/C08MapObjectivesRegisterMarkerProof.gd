extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.registerMarker(Prov<? extends ObjectiveMarker>...) (N2706, core/src/mindustry/game/MapObjectives.java)
	var r: Dictionary = state.source_map_objectives_register_marker_state(["ShapeTextMarker", "PointMarker"], [], [], {})
	proof["register_marker_types_appended"] = r.get("all_marker_types") == ["ShapeTextMarker", "PointMarker"]
	proof["register_marker_names_camelized"] = r.get("all_marker_type_names") == ["shapeText", "point"]
	proof["register_marker_name_map"] = r.get("marker_name_to_type") == {"ShapeText": "ShapeTextMarker", "shapeText": "ShapeTextMarker", "Point": "PointMarker", "point": "PointMarker"}
	proof["register_marker_class_tags"] = r.get("class_tags") == [["shapeText", "ShapeTextMarker"], ["ShapeText", "ShapeTextMarker"], ["point", "PointMarker"], ["Point", "PointMarker"]]
	var dup: Dictionary = state.source_map_objectives_register_marker_state(["PointMarker"], r.get("all_marker_types"), r.get("all_marker_type_names"), r.get("marker_name_to_type"))
	proof["register_marker_duplicate_appends"] = dup.get("all_marker_types").size() == 3 and dup.get("all_marker_type_names").size() == 3 and dup.get("marker_name_to_type").size() == 4
	proof["register_marker_empty_noop"] = state.source_map_objectives_register_marker_state([], [], [], {}).get("all_marker_types") == []
	proof["register_marker_input_untouched"] = r.get("all_marker_types") == ["ShapeTextMarker", "PointMarker"]
	proof["register_marker_deterministic"] = state.source_map_objectives_register_marker_state(["ShapeTextMarker", "PointMarker"], [], [], {}).get("marker_name_to_type") == r.get("marker_name_to_type")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesRegisterMarkerProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
