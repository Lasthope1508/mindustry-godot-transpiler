extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_serializer_music_container_read_state(true, "boss", "MusicContainer")
	proof["string_name"] = r.get("result").get("name") == "boss"
	proof["result_type"] = r.get("result").get("type") == "MusicContainer"
	proof["op_shape"] = r.get("ops") == [["new_music_container", "boss"]]
	proof["evaluated_when_string"] = r.get("as_string_evaluated") == true
	var n: Dictionary = state.source_json_io_serializer_music_container_read_state(false, "boss", null)
	proof["non_string_empty"] = n.get("result").get("name") == ""
	proof["non_string_not_evaluated"] = n.get("as_string_evaluated") == false
	proof["empty_string_kept"] = state.source_json_io_serializer_music_container_read_state(true, "", null).get("result").get("name") == ""
	proof["completed"] = r.get("completed") == true and n.get("completed") == true
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOSerializerMusicContainerReadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
