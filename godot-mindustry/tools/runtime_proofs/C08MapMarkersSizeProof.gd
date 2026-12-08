extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapMarkers.size() (N2634):
# MapMarkers.size() (core/src/mindustry/game/MapMarkers.java):
# public int size(){
# return all.size;
# Frame: The frame hands the precomputed count.

	proof['map_markers_size_three'] = map_objectives_state.source_map_markers_size_state(3).get("size") == 3
	proof['map_markers_size_zero'] = map_objectives_state.source_map_markers_size_state(0).get("size") == 0
	proof['map_markers_size_is_int'] = typeof(map_objectives_state.source_map_markers_size_state(3).get("size")) == TYPE_INT
	proof['map_markers_size_idempotent'] = map_objectives_state.source_map_markers_size_state(3) == map_objectives_state.source_map_markers_size_state(3)
	proof['map_markers_size_returns_int'] = typeof(map_objectives_state.source_map_markers_size_state(7).get("size")) == TYPE_INT
	proof['map_markers_size_result_has_key'] = map_objectives_state.source_map_markers_size_state(7).has("size")
	proof['map_markers_size_result_size_one'] = map_objectives_state.source_map_markers_size_state(7).size() == 1
	proof['map_markers_size_large'] = map_objectives_state.source_map_markers_size_state(100).get("size") == 100

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapMarkersSizeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
