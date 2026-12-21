extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_serializer_unlockable_content_read_state(false, "duo", {"name": "duo"}, true, "UnlockableContent")
	proof["happy_result"] = r.get("result") == {"name": "duo"}
	proof["happy_ops_order"] = r.get("ops") == [["as_string"], ["by_name", "duo"]]
	var n: Dictionary = state.source_json_io_serializer_unlockable_content_read_state(true, "duo", {"name": "duo"}, true, "UnlockableContent")
	proof["null_returns_null"] = n.get("result") == null and n.get("ops") == []
	proof["null_no_as_string"] = n.get("as_string_evaluated") == false and n.get("by_name_evaluated") == false
	var m: Dictionary = state.source_json_io_serializer_unlockable_content_read_state(false, "water", {"name": "water"}, false, "UnlockableContent")
	proof["non_unlockable_null"] = m.get("result") == null
	proof["by_name_evaluated"] = r.get("by_name_evaluated") == true and m.get("by_name_evaluated") == true
	proof["as_string_evaluated"] = r.get("as_string_evaluated") == true and m.get("as_string_evaluated") == true
	proof["completed_true"] = r.get("completed") == true and n.get("completed") == true and m.get("completed") == true
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOSerializerUnlockableContentReadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
