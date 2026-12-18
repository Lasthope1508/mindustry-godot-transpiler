extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var marker: Dictionary = {"text": "old", "fetched_text": "old-fetched", "world": true}
	var r: Dictionary = state.source_map_objectives_objective_marker_set_text_state(marker, "new", true)
	proof["set_text_identity"] = is_same(r.get("marker"), marker)
	proof["set_text_no_calls"] = r.get("calls") == []
	proof["set_text_unchanged"] = marker == {"text": "old", "fetched_text": "old-fetched", "world": true}
	var rn: Dictionary = state.source_map_objectives_objective_marker_set_text_state(marker, null, false)
	proof["set_text_null_text"] = is_same(rn.get("marker"), marker) and rn.get("calls") == []
	proof["set_text_fetch_ignored"] = state.source_map_objectives_objective_marker_set_text_state(marker, "@key", false).get("changed") == false and r.get("changed") == false
	proof["set_text_keys"] = r.keys() == ["marker", "calls", "changed"]
	var other: Dictionary = {}
	proof["set_text_second_marker"] = is_same(state.source_map_objectives_objective_marker_set_text_state(other, "x", true).get("marker"), other) and other.is_empty()
	proof["set_text_changed_false"] = rn.get("changed") == false
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ObjectiveMarkerSetTextProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
