extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_serializer_color_write_state(true, "ff0000ff", "Color")
	proof["hex_written"] = r.get("written") == "ff0000ff"
	proof["op_shape"] = r.get("ops") == [["write_value", "ff0000ff"]]
	proof["completed"] = r.get("completed") == true and r.get("error") == ""
	proof["white_written"] = state.source_json_io_serializer_color_write_state(true, "ffffffff", null).get("written") == "ffffffff"
	proof["empty_string_kept"] = state.source_json_io_serializer_color_write_state(true, "", null).get("written") == ""
	var e: Dictionary = state.source_json_io_serializer_color_write_state(false, "ff0000ff", null)
	proof["null_object_throws"] = e.get("error") == "NullPointerException" and e.get("completed") == false
	proof["null_object_no_ops"] = e.get("ops").is_empty()
	proof["known_type_ignored"] = state.source_json_io_serializer_color_write_state(true, "00000000", "Other").get("written") == "00000000"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOSerializerColorWriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
