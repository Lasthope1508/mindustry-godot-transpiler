extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var marker := {"token": "m1"}
	var result: Dictionary = state.source_map_objectives_objective_marker_read_state(marker, true, "white")
	proof["read_fields_first"] = result.get("calls")[0] == ["json_read_fields"]
	proof["set_texture_second"] = result.get("calls").size() == 2 and result.get("calls")[1][0] == "set_texture"
	proof["texture_name_passthrough"] = result.get("calls")[1][1] == "white" and result.get("texture_name") == "white"
	proof["marker_identity"] = is_same(result.get("marker"), marker)
	var absent: Dictionary = state.source_map_objectives_objective_marker_read_state(marker, false, "ignored")
	proof["absent_single_call"] = absent.get("calls").size() == 1
	proof["absent_texture_null"] = absent.get("texture_name") == null
	proof["absent_marker_identity"] = is_same(absent.get("marker"), marker)
	proof["calls_fresh"] = not is_same(result.get("calls"), absent.get("calls"))

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesObjectiveMarkerReadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
