extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var m1: Dictionary = {"token": "a", "array_index": 0}
	var m2: Dictionary = {"token": "b", "array_index": 1}
	var map: Dictionary = {5: m1, 9: m2}
	var r: Dictionary = state.source_map_markers_write_state(map)
	proof["write_calls_jsonio_write_bytes"] = r.get("calls") == [["json_io_write_bytes", "ObjectiveMarker"]]
	proof["write_map_identity"] = is_same(r.get("map"), map)
	proof["write_count"] = r.get("count") == 2
	proof["write_marker_class"] = r.get("marker_class") == "ObjectiveMarker"
	var empty: Dictionary = state.source_map_markers_write_state({})
	proof["write_empty_map"] = empty.get("count") == 0 and empty.get("calls") == [["json_io_write_bytes", "ObjectiveMarker"]]
	var single: Dictionary = state.source_map_markers_write_state({1: m1})
	proof["write_single_marker"] = single.get("count") == 1
	proof["write_does_not_mutate"] = map.size() == 2 and m1.get("array_index") == 0 and m2.get("array_index") == 1
	proof["write_call_shape"] = r.get("calls").size() == 1 and r.get("calls")[0].size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapMarkersWriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
