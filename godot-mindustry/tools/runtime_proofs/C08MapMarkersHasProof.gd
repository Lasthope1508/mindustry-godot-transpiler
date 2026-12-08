extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapMarkers.has(int) (N2634):
# MapMarkers.has(int) (core/src/mindustry/game/MapMarkers.java):
# public boolean has(int id){
# return get(id) != null;
# Frame: Delegate into get() in the same slot; the frame hands the precomputed presence bool.

	proof['map_markers_has_true'] = map_objectives_state.source_map_markers_has_state(true).get("has") == true
	proof['map_markers_has_false'] = map_objectives_state.source_map_markers_has_state(false).get("has") == false
	proof['map_markers_has_is_bool'] = typeof(map_objectives_state.source_map_markers_has_state(true).get("has")) == TYPE_BOOL
	proof['map_markers_has_idempotent'] = map_objectives_state.source_map_markers_has_state(true) == map_objectives_state.source_map_markers_has_state(true)
	proof['map_markers_has_returns_bool'] = typeof(map_objectives_state.source_map_markers_has_state(false).get("has")) == TYPE_BOOL
	proof['map_markers_has_result_has_key'] = map_objectives_state.source_map_markers_has_state(true).has("has")
	proof['map_markers_has_result_size_one'] = map_objectives_state.source_map_markers_has_state(true).size() == 1
	proof['map_markers_has_false_is_not_true'] = map_objectives_state.source_map_markers_has_state(false).get("has") != true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapMarkersHasProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
