extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var thread_map := {"47": {"author": "tinport", "thread_link": "thread-47", "map_file_link": "map-47"}, "76": {"author": "zz", "thread_link": "thread-76", "map_file_link": ""}, "0": {"author": "", "thread_link": "", "map_file_link": ""}}
	proof["not_generate_returns_null"] = state.source_sector_submissions_get_sector_thread_state(47, false, thread_map).get("thread") == null
	proof["generate_absent_returns_null"] = state.source_sector_submissions_get_sector_thread_state(999, true, thread_map).get("thread") == null
	proof["empty_map_link_returns_thread"] = state.source_sector_submissions_get_sector_thread_state(76, true, thread_map).get("thread") == "thread-76"
	proof["map_link_wins"] = state.source_sector_submissions_get_sector_thread_state(47, true, thread_map).get("thread") == "map-47"
	proof["both_empty_returns_empty"] = state.source_sector_submissions_get_sector_thread_state(0, true, thread_map).get("thread") == ""
	proof["other_sector_not_matched"] = state.source_sector_submissions_get_sector_thread_state(48, true, thread_map).get("thread") == null
	proof["empty_map_empty_thread_not_null"] = state.source_sector_submissions_get_sector_thread_state(0, true, thread_map).get("thread") != null
	proof["thread_link_preserved_exact"] = state.source_sector_submissions_get_sector_thread_state(76, true, thread_map).get("thread") == "thread-76" and thread_map.get("76").get("author") == "zz"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorSubmissionsGetSectorThreadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
