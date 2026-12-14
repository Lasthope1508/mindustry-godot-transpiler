extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var entries: Array = [{"key": 3, "value": "alpha"}, {"key": 40000, "value": "beta"}]
	var r: Dictionary = state.source_save_version_write_entity_mapping_state(entries)
	proof["size_short_first"] = r.get("ops")[0] == ["write_short", 2]
	proof["entry_order"] = r.get("ops")[1] == ["write_short", 3] and r.get("ops")[3] == ["write_short", -25536]
	proof["key_short_wrap"] = r.get("ops")[3][1] == -25536
	proof["utf_values"] = r.get("ops")[2] == ["write_utf", "alpha"] and r.get("ops")[4] == ["write_utf", "beta"]
	proof["empty_zero"] = state.source_save_version_write_entity_mapping_state([]).get("ops") == [["write_short", 0]]
	proof["ops_size"] = r.get("ops").size() == 5
	proof["independent_calls"] = state.source_save_version_write_entity_mapping_state(entries).get("ops") == r.get("ops")
	proof["count_returned"] = r.get("count") == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveVersionWriteEntityMappingProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
