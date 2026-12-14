extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var m: Dictionary = {"id": 1}
	var c: Dictionary = {"id": 2}
	var g: Dictionary = {"id": 3}
	var lm: Dictionary = {"id": 4}
	var lc: Dictionary = {"id": 5}
	var lg: Dictionary = {"id": 6}
	var r: Dictionary = state.source_planet_load_state(false, true, m, c, g, lm, lc, lg)
	proof["planet_load_super_first"] = r.get("ops")[0] == ["super_load"]
	proof["planet_load_ops_order"] = r.get("ops") == [["super_load"], ["mesh_loader_get"], ["cloud_mesh_loader_get"], ["grid_mesh_loader_get"]]
	proof["planet_load_identities"] = is_same(r.get("mesh"), lm) and is_same(r.get("cloud_mesh"), lc) and is_same(r.get("grid_mesh"), lg)
	var nogrid: Dictionary = state.source_planet_load_state(false, false, m, c, g, lm, lc, lg)
	proof["planet_load_grid_kept_when_absent"] = is_same(nogrid.get("grid_mesh"), g) and nogrid.get("ops").size() == 3
	var head: Dictionary = state.source_planet_load_state(true, true, m, c, g, lm, lc, lg)
	proof["planet_load_headless_only_super"] = head.get("ops") == [["super_load"]]
	proof["planet_load_headless_keeps_all"] = is_same(head.get("mesh"), m) and is_same(head.get("cloud_mesh"), c) and is_same(head.get("grid_mesh"), g)
	proof["planet_load_mesh_cloud_without_grid"] = is_same(nogrid.get("mesh"), lm) and is_same(nogrid.get("cloud_mesh"), lc)
	proof["planet_load_result_keys"] = r.has("mesh") and r.has("cloud_mesh") and r.has("grid_mesh") and r.has("ops")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetLoadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
