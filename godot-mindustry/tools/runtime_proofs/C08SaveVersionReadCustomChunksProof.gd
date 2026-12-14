extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var entries: Array = [{"name": "a", "known": true}, {"name": "x", "known": false}, {"name": "b", "known": true}]
	var r: Dictionary = state.source_save_version_read_custom_chunks_state(entries)
	proof["amount_first"] = r.get("ops")[0] == ["read_int", 3]
	proof["utf_each"] = r.get("ops")[1] == ["read_utf", "a"] and r.get("ops")[3] == ["read_utf", "x"] and r.get("ops")[5] == ["read_utf", "b"]
	proof["known_read"] = r.get("ops")[2] == ["read_chunk", "a"] and r.get("ops")[6] == ["read_chunk", "b"]
	proof["unknown_skip"] = r.get("ops")[4] == ["skip_chunk", "x"]
	proof["order_preserved"] = r.get("ops").size() == 7
	proof["read_names"] = r.get("read_names") == ["a", "b"]
	proof["skipped_names"] = r.get("skipped_names") == ["x"]
	var empty: Dictionary = state.source_save_version_read_custom_chunks_state([])
	proof["empty_amount_zero"] = empty.get("ops") == [["read_int", 0]] and empty.get("read_names").is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveVersionReadCustomChunksProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
