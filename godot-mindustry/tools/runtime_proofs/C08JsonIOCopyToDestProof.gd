extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_copy_to_dest_state({"a": 1, "b": 2}, {"a": 9, "c": 3})
	proof["copy_fields_op"] = r.get("ops")[0][0] == "copy_fields"
	proof["fields_overlaid"] = r.get("result") == {"a": 1, "b": 2, "c": 3}
	proof["dest_only_field_kept"] = r.get("result").get("c") == 3
	proof["copied_fields_order"] = r.get("copied_fields") == ["a", "b"]
	proof["completed"] = r.get("completed") == true
	var e: Dictionary = state.source_json_io_copy_to_dest_state({}, {"x": 1})
	proof["empty_source_keeps_dest"] = e.get("result") == {"x": 1} and e.get("copied_fields") == []
	var nd: Dictionary = state.source_json_io_copy_to_dest_state("src", "dst")
	proof["non_dict_dest_returned"] = nd.get("result") == "dst" and nd.get("copied_fields") == []
	var nested: Dictionary = state.source_json_io_copy_to_dest_state({"n": {"v": 1}}, {})
	proof["nested_field_copied"] = nested.get("result") == {"n": {"v": 1}}
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOCopyToDestProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
