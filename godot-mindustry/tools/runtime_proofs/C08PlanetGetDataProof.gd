extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var parsed: Dictionary = {"attack_sectors": [0, 2]}
	var loaded: Dictionary = state.source_planet_get_data_state(true, null, "serpulo", true, parsed, 3)
	proof["planet_get_data_loads"] = is_same(loaded.get("data"), parsed) and loaded.get("enemy_base_sectors") == [0, 2]
	var cached: Dictionary = {"attack_sectors": [1]}
	var rc: Dictionary = state.source_planet_get_data_state(true, cached, "serpulo", true, parsed, 3)
	proof["planet_get_data_cached"] = is_same(rc.get("data"), cached) and rc.get("ops") == [] and rc.get("file_path") == null
	var rn: Dictionary = state.source_planet_get_data_state(false, null, "serpulo", true, parsed, 3)
	proof["planet_get_data_no_load"] = rn.get("data") == null and rn.get("ops") == []
	var rm: Dictionary = state.source_planet_get_data_state(true, null, "erekir", false, parsed, 3)
	proof["planet_get_data_missing_file"] = rm.get("data") == null and rm.get("file_path") == "planets/erekir.json" and rm.get("enemy_base_sectors") == []
	var rb: Dictionary = state.source_planet_get_data_state(true, null, "x", true, {"attack_sectors": [-1, 0, 3, 2]}, 3)
	proof["planet_get_data_bounds"] = rb.get("enemy_base_sectors") == [0, 2]
	var rd: Dictionary = state.source_planet_get_data_state(true, null, "x", true, {"attack_sectors": [1, 1]}, 3)
	proof["planet_get_data_duplicates"] = rd.get("enemy_base_sectors") == [1, 1]
	var re: Dictionary = state.source_planet_get_data_state(true, null, "x", true, {"attack_sectors": []}, 3)
	proof["planet_get_data_empty_attack"] = re.get("enemy_base_sectors") == [] and re.get("data") != null
	proof["planet_get_data_path"] = loaded.get("file_path") == "planets/serpulo.json"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetGetDataProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
