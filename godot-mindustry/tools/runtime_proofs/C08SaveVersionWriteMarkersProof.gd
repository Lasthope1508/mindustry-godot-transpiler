extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var markers := {"token": "m1"}
	var other := {"token": "m2"}
	var r: Dictionary = state.source_save_version_write_markers_state(markers)
	proof["single_op"] = r.get("ops").size() == 1
	proof["op_name"] = r.get("ops")[0][0] == "markers_write"
	proof["identity_markers"] = is_same(r.get("ops")[0][1], markers)
	proof["ops_size_one"] = r.get("ops") == [["markers_write", markers]]
	proof["markers_returned"] = is_same(r.get("markers"), markers)
	proof["distinct_instances"] = is_same(state.source_save_version_write_markers_state(other).get("markers"), other) and not is_same(r.get("markers"), other)
	proof["null_markers"] = state.source_save_version_write_markers_state(null).get("ops") == [["markers_write", null]]
	proof["independent_calls"] = state.source_save_version_write_markers_state(markers).get("ops").size() == 1 and r.get("ops").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveVersionWriteMarkersProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
