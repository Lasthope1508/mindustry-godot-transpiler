extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_serializer_color_read_state(true, "ff0000ff", {"r": 1.0, "a": 1.0}, {"r": 0.0}, "Color")
	proof["string_value_of"] = r.get("result") == {"r": 1.0, "a": 1.0}
	proof["string_ops"] = r.get("ops") == [["color_value_of", "ff0000ff"]]
	proof["string_as_string_evaluated"] = r.get("as_string_evaluated") == true
	var o: Dictionary = state.source_json_io_serializer_color_read_state(false, "ff0000ff", {"r": 1.0}, {"g": 0.5}, "Color")
	proof["object_new_color"] = o.get("ops")[0] == ["new_color"]
	proof["object_read_fields_ops"] = o.get("ops") == [["new_color"], ["read_fields"]]
	proof["object_result"] = o.get("result") == {"g": 0.5}
	proof["object_no_as_string"] = o.get("as_string_evaluated") == false
	proof["completed"] = r.get("completed") == true and o.get("completed") == true
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOSerializerColorReadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
