extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var marker: Dictionary = {"texture": "old-region", "world": false}
	var r: Dictionary = state.source_map_objectives_objective_marker_set_texture_state(marker, "new-region")
	proof["set_texture_identity"] = is_same(r.get("marker"), marker)
	proof["set_texture_no_calls"] = r.get("calls") == []
	proof["set_texture_unchanged"] = marker == {"texture": "old-region", "world": false}
	var rn: Dictionary = state.source_map_objectives_objective_marker_set_texture_state(marker, null)
	proof["set_texture_null"] = is_same(rn.get("marker"), marker) and rn.get("calls") == []
	proof["set_texture_string_ignored"] = state.source_map_objectives_objective_marker_set_texture_state(marker, 42).get("changed") == false and r.get("changed") == false
	proof["set_texture_keys"] = r.keys() == ["marker", "calls", "changed"]
	var other: Dictionary = {}
	proof["set_texture_second_marker"] = is_same(state.source_map_objectives_objective_marker_set_texture_state(other, "x").get("marker"), other) and other.is_empty()
	proof["set_texture_changed_false"] = rn.get("changed") == false
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ObjectiveMarkerSetTextureProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
