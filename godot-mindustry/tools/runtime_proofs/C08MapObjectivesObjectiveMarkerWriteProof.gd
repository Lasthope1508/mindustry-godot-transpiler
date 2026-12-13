extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var nested: Dictionary = {"x": 1}
	var marker: Dictionary = {"text": "hi", "pos": nested, "hidden": false}
	var r: Dictionary = state.source_map_objectives_objective_marker_write_state(marker)
	proof["omw_calls_write_fields"] = r.get("calls") == [["json_write_fields"]]
	proof["omw_marker_identity"] = is_same(r.get("marker"), marker)
	proof["omw_fields_keys"] = r.get("fields") == ["text", "pos", "hidden"]
	var e: Dictionary = state.source_map_objectives_objective_marker_write_state({})
	proof["omw_empty_marker"] = e.get("fields") == [] and e.get("field_count") == 0 and e.get("calls") == [["json_write_fields"]]
	proof["omw_field_count"] = r.get("field_count") == 3
	proof["omw_input_not_mutated"] = marker.size() == 3 and marker.get("text") == "hi"
	proof["omw_nested_value_identity"] = is_same(r.get("marker").get("pos"), nested)
	var one: Dictionary = state.source_map_objectives_objective_marker_write_state({"only": 7})
	proof["omw_single_field"] = one.get("fields") == ["only"] and one.get("field_count") == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesObjectiveMarkerWriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
