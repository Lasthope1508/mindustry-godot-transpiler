extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var chunks: Array = [{"name": "a", "should_write": true, "write_net": true}, {"name": "b", "should_write": false, "write_net": true}, {"name": "c", "should_write": true, "write_net": false}, {"name": "d", "should_write": true, "write_net": true}]
	var local_r: Dictionary = state.source_save_version_write_custom_chunks_state(chunks, false)
	var net_r: Dictionary = state.source_save_version_write_custom_chunks_state(chunks, true)
	proof["count_first"] = local_r.get("ops")[0] == ["write_int", 3] and net_r.get("ops")[0] == ["write_int", 2]
	proof["filter_should_write"] = not local_r.get("selected").has("b") and not net_r.get("selected").has("b")
	proof["net_filter"] = net_r.get("selected") == ["a", "d"]
	proof["non_net_keeps"] = local_r.get("selected").has("c")
	proof["order_preserved"] = local_r.get("selected") == ["a", "c", "d"]
	proof["utf_before_chunk"] = local_r.get("ops")[1] == ["write_utf", "a"] and local_r.get("ops")[2] == ["write_chunk", "a"] and local_r.get("ops").size() == 7
	var empty: Dictionary = state.source_save_version_write_custom_chunks_state([], true)
	proof["empty_zero"] = empty.get("ops") == [["write_int", 0]] and empty.get("count") == 0
	proof["selected_names"] = local_r.get("count") == 3 and net_r.get("count") == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveVersionWriteCustomChunksProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
