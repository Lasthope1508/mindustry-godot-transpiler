extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var old: Dictionary = {"id": 1}
	var fresh: Dictionary = {"id": 2}
	var r: Dictionary = state.source_planet_reload_mesh_state(false, old, fresh)
	proof["planet_reload_mesh_dispose_when_present"] = r.get("ops") == [["dispose_mesh"]]
	proof["planet_reload_mesh_new_identity"] = is_same(r.get("mesh"), fresh)
	var null_old: Dictionary = state.source_planet_reload_mesh_state(false, null, fresh)
	proof["planet_reload_mesh_no_dispose_when_null"] = null_old.get("ops", [1]).is_empty() and is_same(null_old.get("mesh"), fresh)
	var head: Dictionary = state.source_planet_reload_mesh_state(true, old, fresh)
	proof["planet_reload_mesh_headless_keeps"] = is_same(head.get("mesh"), old)
	proof["planet_reload_mesh_headless_no_ops"] = head.get("ops", [1]).is_empty()
	proof["planet_reload_mesh_headless_new_ignored"] = not is_same(head.get("mesh"), fresh)
	proof["planet_reload_mesh_null_headless"] = state.source_planet_reload_mesh_state(true, null, fresh).get("mesh") == null
	proof["planet_reload_mesh_ops_single"] = r.get("ops", []).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetReloadMeshProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
