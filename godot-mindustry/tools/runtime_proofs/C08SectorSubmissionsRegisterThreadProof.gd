extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var thread_map := {"47": {"author": "tinport", "thread_link": "old-thread", "map_file_link": "map-47"}, "76": {"author": "zz", "thread_link": "thread-76", "map_file_link": ""}}
	var r := state.source_sector_submissions_register_thread_state(47, "new-thread", thread_map)
	proof["fresh_submission_put"] = r.get("thread_map").get("47").get("thread_link") == "new-thread"
	proof["author_empty"] = r.get("thread_map").get("47").get("author") == ""
	proof["map_link_empty"] = r.get("thread_map").get("47").get("map_file_link") == ""
	proof["overwrite_resets_author"] = r.get("thread_map").get("47").get("author") != "tinport"
	proof["overwrite_resets_map_link"] = r.get("thread_map").get("47").get("map_file_link") != "map-47"
	proof["other_entries_preserved"] = r.get("thread_map").get("76").get("thread_link") == "thread-76" and r.get("thread_map").get("76").get("author") == "zz"
	proof["input_not_mutated"] = thread_map.get("47").get("thread_link") == "old-thread" and thread_map.get("47").get("author") == "tinport"
	var empty := state.source_sector_submissions_register_thread_state(1, "", {})
	proof["empty_link_stored"] = empty.get("thread_map").get("1").get("thread_link") == ""
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorSubmissionsRegisterThreadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
