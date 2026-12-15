extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var ok: Dictionary = state.source_maps_write_cache_state("cache.bin", 7, [1, 258], "", "")
	proof["open_write_buffer"] = ok.get("ops")[0] == ["open_write", "cache.bin", false, 8192]
	proof["version_byte_zero"] = ok.get("ops")[1] == ["write_byte", 0]
	proof["spawns_write_int"] = ok.get("ops")[2] == ["write_int", 7]
	proof["teamsize_low_byte"] = ok.get("ops")[3] == ["write_byte", 2]
	proof["team_bytes_low"] = ok.get("bytes") == [0, 2, 1, 2] and ok.get("completed") == true
	proof["close_last"] = ok.get("ops")[ok.get("ops").size() - 1] == ["close_stream"] and ok.get("stream_closed") == true
	var thr: Dictionary = state.source_maps_write_cache_state("cache.bin", 7, [1], "write_spawns", "disk full")
	proof["throw_still_closes"] = thr.get("ops")[thr.get("ops").size() - 1] == ["close_stream"] and thr.get("completed") == false
	proof["throw_propagates"] = thr.get("error") == "disk full" and thr.get("thrown") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapsWriteCacheProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
