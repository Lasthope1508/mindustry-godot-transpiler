extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_serializer_team_read_state(5, "team5", "Team")
	proof["result_returned"] = r.get("result") == "team5"
	proof["op_shape"] = r.get("ops") == [["team_get", 5]]
	proof["completed"] = r.get("completed") == true
	proof["zero_id"] = state.source_json_io_serializer_team_read_state(0, "derelict", null).get("ops") == [["team_get", 0]]
	proof["negative_id"] = state.source_json_io_serializer_team_read_state(-2, "neg", null).get("result") == "neg"
	proof["null_result_kept"] = state.source_json_io_serializer_team_read_state(9, null, null).get("result") == null
	proof["type_ignored"] = state.source_json_io_serializer_team_read_state(5, "team5", "Other").get("result") == "team5"
	proof["as_int_verbatim"] = state.source_json_io_serializer_team_read_state(255, "t", null).get("ops") == [["team_get", 255]]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOSerializerTeamReadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
