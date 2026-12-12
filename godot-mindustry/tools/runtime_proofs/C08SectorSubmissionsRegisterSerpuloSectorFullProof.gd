extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var thread_map := {"202": {"author": "old", "thread_link": "thread-202", "map_file_link": "old-map"}}
	var r := state.source_sector_submissions_register_serpulo_sector_full_state(202, "D&X", "map-202", 33, 6.0, "serpulo", null, false, thread_map)
	proof["existing_thread_link_preserved"] = r.get("thread_map").get("202").get("thread_link") == "thread-202"
	proof["author_and_link_overwritten"] = r.get("thread_map").get("202").get("author") == "D&X" and r.get("thread_map").get("202").get("map_file_link") == "map-202" and thread_map.get("202").get("author") == "old"
	var bundled := state.source_sector_submissions_register_serpulo_sector_full_state(202, "D&X", "map-202", 33, 6.0, "serpulo", "bundle-credit", false, {})
	proof["bundle_credit_kept"] = bundled.get("preset").get("credit") == "bundle-credit"
	var empty_credit := state.source_sector_submissions_register_serpulo_sector_full_state(202, "D&X", "map-202", 33, 6.0, "serpulo", "", false, {})
	proof["empty_credit_kept"] = empty_credit.get("preset").get("credit") == ""
	proof["positive_difficulty_set"] = r.get("preset").get("difficulty") == PackedFloat32Array([6.0])[0]
	var neg := state.source_sector_submissions_register_serpulo_sector_full_state(6, "a", "m", -1, -3.0, "serpulo", null, false, {})
	var nan_diff := state.source_sector_submissions_register_serpulo_sector_full_state(6, "a", "m", -1, NAN, "serpulo", null, false, {})
	proof["nonpositive_difficulty_default"] = neg.get("preset").get("difficulty") == 0.0 and nan_diff.get("preset").get("difficulty") == 0.0
	proof["positive_capture_wave_set"] = r.get("preset").get("capture_wave") == 33 and r.get("generate_enemy_base") == false
	var zero_cap := state.source_sector_submissions_register_serpulo_sector_full_state(6, "a", "m", 0, 9.0, "serpulo", null, false, {})
	proof["nonpositive_capture_sets_generate"] = zero_cap.get("preset").get("capture_wave") == 0 and zero_cap.get("generate_enemy_base") == true
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorSubmissionsRegisterSerpuloSectorFullProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
