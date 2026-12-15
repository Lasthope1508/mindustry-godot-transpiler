extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_save_file_reader_read_string_map_state(2, [{"key": "a", "value": "1"}, {"key": "b", "value": "2"}])
	proof["read_short_first"] = r.get("ops")[0] == ["read_short", 2]
	proof["key_value_order"] = r.get("ops")[1] == ["read_utf", "a"] and r.get("ops")[2] == ["read_utf", "1"] and r.get("ops")[3] == ["read_utf", "b"]
	proof["result_map"] = r.get("result") == {"a": "1", "b": "2"}
	proof["duplicate_key_overwrites"] = state.source_save_file_reader_read_string_map_state(2, [{"key": "a", "value": "1"}, {"key": "a", "value": "9"}]).get("result") == {"a": "9"}
	proof["negative_size_empty"] = state.source_save_file_reader_read_string_map_state(-3, []).get("result") == {}
	proof["zero_size_empty"] = state.source_save_file_reader_read_string_map_state(0, []).get("ops") == [["read_short", 0]]
	proof["eof_throws"] = state.source_save_file_reader_read_string_map_state(2, [{"key": "a", "value": "1"}]).get("thrown") == true
	proof["count_value"] = r.get("count") == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveFileReaderReadStringMapProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
