extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var thread_map := {"47": {"author": "old", "thread_link": "thread-47", "map_file_link": "old-map"}}
	var r := state.source_sector_submissions_register_serpulo_sector_state(47, "tinport", "map-47", "serpulo", null, false, thread_map)
	var full := state.source_sector_submissions_register_serpulo_sector_full_state(47, "tinport", "map-47", -1, 0.0, "serpulo", null, false, thread_map)
	proof["delegate_equals_full"] = r == full
	proof["preset_name_built"] = r.get("preset").get("name") == "sector-serpulo-47"
	proof["file_name_hidden"] = r.get("preset").get("file_name") == "hidden/47"
	proof["credit_from_author"] = r.get("preset").get("credit") == "tinport"
	proof["require_unlock_false"] = r.get("preset").get("require_unlock") == false
	proof["difficulty_default_zero"] = r.get("preset").get("difficulty") == 0.0
	proof["capture_wave_default_zero"] = r.get("preset").get("capture_wave") == 0
	proof["generate_enemy_base_set"] = r.get("generate_enemy_base") == true and r.get("thread_map").get("47").get("thread_link") == "thread-47"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorSubmissionsRegisterSerpuloSectorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
