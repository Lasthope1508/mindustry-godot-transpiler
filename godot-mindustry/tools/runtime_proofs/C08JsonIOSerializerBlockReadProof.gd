extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_serializer_block_read_state("duo", {"name": "duo"}, "scatter", {"name": "scatter"}, {"name": "air"}, "Block")
	proof["happy_result"] = r.get("result") == {"name": "duo"}
	proof["happy_no_fallback"] = r.get("fallback_evaluated") == false and r.get("as_string_calls") == 1
	var m: Dictionary = state.source_json_io_serializer_block_read_state("old-duo", null, "duo", {"name": "duo"}, {"name": "air"}, "Block")
	proof["miss_fallback_result"] = m.get("result") == {"name": "duo"} and m.get("fallback_evaluated") == true
	proof["miss_ops_order"] = m.get("ops") == [["as_string"], ["get_by_name", "block", "old-duo"], ["as_string"], ["fallback_get", "old-duo", ""], ["get_by_name", "block", "duo"]]
	proof["fallback_default_empty"] = m.get("ops")[3] == ["fallback_get", "old-duo", ""]
	var d: Dictionary = state.source_json_io_serializer_block_read_state("nope", null, "", null, {"name": "air"}, "Block")
	proof["double_miss_air"] = d.get("result") == {"name": "air"}
	proof["as_string_called_twice_on_miss"] = m.get("as_string_calls") == 2 and d.get("as_string_calls") == 2
	proof["completed_true"] = r.get("completed") == true and m.get("completed") == true and d.get("completed") == true
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOSerializerBlockReadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
