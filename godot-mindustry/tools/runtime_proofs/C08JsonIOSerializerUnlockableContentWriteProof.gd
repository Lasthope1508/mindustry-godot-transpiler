extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_serializer_unlockable_content_write_state(true, "copper", "UnlockableContent")
	proof["name_written"] = r.get("written") == "copper"
	proof["op_shape"] = r.get("ops") == [["write_value", "copper"]]
	proof["completed"] = r.get("completed") == true and r.get("error") == ""
	var n: Dictionary = state.source_json_io_serializer_unlockable_content_write_state(false, "copper", null)
	proof["null_object_writes_null"] = n.get("written") == null and n.get("ops") == [["write_value", null]]
	proof["null_object_completed"] = n.get("completed") == true
	proof["null_name_written"] = state.source_json_io_serializer_unlockable_content_write_state(true, null, null).get("written") == null
	proof["no_throw"] = n.get("error") == ""
	proof["known_type_ignored"] = state.source_json_io_serializer_unlockable_content_write_state(true, "copper", "Other").get("written") == "copper"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOSerializerUnlockableContentWriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
