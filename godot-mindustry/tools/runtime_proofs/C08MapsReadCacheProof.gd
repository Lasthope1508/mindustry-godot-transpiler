extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var ok: Dictionary = state.source_maps_read_cache_state("cache.bin", 0, 9, 2, [1, 2, 3], "", "")
	proof["open_read_buffer"] = ok.get("ops")[0] == ["open_read", "cache.bin", 8192]
	proof["version_discarded"] = ok.get("ops")[1] == ["read_byte_discard", 0]
	proof["spawns_assigned"] = ok.get("spawns") == 9 and ok.get("ops")[2] == ["read_int", 9]
	proof["teamsize_signed"] = ok.get("teamsize") == 2
	var neg: Dictionary = state.source_maps_read_cache_state("cache.bin", 0, 9, 200, [1, 2], "", "")
	proof["negative_teamsize_none"] = neg.get("teamsize") == -56 and neg.get("teams").is_empty() and neg.get("completed") == true
	proof["teams_added_order"] = ok.get("teams") == [1, 2] and ok.get("completed") == true
	var thr: Dictionary = state.source_maps_read_cache_state("cache.bin", 0, 9, 2, [1], "read_spawns", "eof")
	proof["throw_still_closes"] = thr.get("ops")[thr.get("ops").size() - 1] == ["close_stream"] and thr.get("spawns") == -1
	proof["throw_propagates"] = thr.get("error") == "eof" and thr.get("thrown") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapsReadCacheProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
