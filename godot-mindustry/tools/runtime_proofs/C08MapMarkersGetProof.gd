extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapMarkers.get(int) (N2634):
# MapMarkers.get(int) (core/src/mindustry/game/MapMarkers.java):
# public @Nullable ObjectiveMarker get(int id){
# return map.get(id);
# Frame: The frame hands marker_present plus the marker value; null when absent.

	proof['map_markers_get_present'] = map_objectives_state.source_map_markers_get_state(true, {"id": 1, "name": "marker-a"}).get("marker").get("id") == 1
	proof['map_markers_get_absent'] = map_objectives_state.source_map_markers_get_state(false, null).get("marker") == null
	proof['map_markers_get_present_name'] = map_objectives_state.source_map_markers_get_state(true, {"id": 1, "name": "marker-a"}).get("marker").get("name") == "marker-a"
	proof['map_markers_get_ignores_marker_when_absent'] = map_objectives_state.source_map_markers_get_state(false, {"id": 2}).get("marker") == null
	proof['map_markers_get_is_variant'] = typeof(map_objectives_state.source_map_markers_get_state(true, {"id": 1}).get("marker")) == TYPE_DICTIONARY
	proof['map_markers_get_idempotent'] = map_objectives_state.source_map_markers_get_state(true, {"id": 1}) == map_objectives_state.source_map_markers_get_state(true, {"id": 1})
	proof['map_markers_get_result_has_key'] = map_objectives_state.source_map_markers_get_state(true, {"id": 1}).has("marker")
	proof['map_markers_get_result_size_one'] = map_objectives_state.source_map_markers_get_state(true, {"id": 1}).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapMarkersGetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
