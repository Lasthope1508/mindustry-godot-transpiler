extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_save_file_reader_write_string_map_state([{"key": "a", "value": "1"}, {"key": "b", "value": "2"}])
	proof["write_short_first"] = r.get("ops")[0] == ["write_short", 2]
	proof["count_value"] = r.get("count") == 2
	proof["key_value_order"] = r.get("ops")[1] == ["write_utf", "a"] and r.get("ops")[2] == ["write_utf", "1"]
	proof["visited_order"] = r.get("ops")[3] == ["write_utf", "b"] and r.get("ops")[4] == ["write_utf", "2"]
	proof["empty_map"] = state.source_save_file_reader_write_string_map_state([]).get("ops") == [["write_short", 0]]
	proof["ops_size"] = r.get("ops").size() == 5
	var big: Array = []
	for i in range(40000):
		big.append({"key": "k", "value": "v"})
	proof["short_wrap"] = state.source_save_file_reader_write_string_map_state(big).get("ops")[0] == ["write_short", -25536]
	proof["independent_calls"] = state.source_save_file_reader_write_string_map_state([{"key": "x", "value": "y"}]).get("count") == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveFileReaderWriteStringMapProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
