extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_serializer_team_write_state(true, 5, "Team")
	proof["id_written"] = r.get("written") == 5
	proof["op_shape"] = r.get("ops") == [["write_value", 5]]
	proof["completed"] = r.get("completed") == true and r.get("error") == ""
	proof["zero_id"] = state.source_json_io_serializer_team_write_state(true, 0, null).get("written") == 0
	proof["negative_id"] = state.source_json_io_serializer_team_write_state(true, -1, null).get("written") == -1
	var e: Dictionary = state.source_json_io_serializer_team_write_state(false, 5, null)
	proof["null_object_throws"] = e.get("error") == "NullPointerException" and e.get("completed") == false
	proof["null_object_no_ops"] = e.get("ops").is_empty()
	proof["known_type_ignored"] = state.source_json_io_serializer_team_write_state(true, 5, "Other").get("written") == 5
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOSerializerTeamWriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
