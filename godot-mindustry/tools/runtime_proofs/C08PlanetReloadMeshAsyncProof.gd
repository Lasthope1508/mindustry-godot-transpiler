extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var old_mesh: Dictionary = {"id": "old"}
	var new_mesh: Dictionary = {"id": "new"}
	var rh: Dictionary = state.source_planet_reload_mesh_async_state(true, old_mesh, new_mesh)
	proof["planet_reload_mesh_async_headless"] = rh.get("ops") == [] and is_same(rh.get("mesh"), old_mesh)
	var rd: Dictionary = state.source_planet_reload_mesh_async_state(false, old_mesh, new_mesh)
	proof["planet_reload_mesh_async_disposes_old"] = rd.get("ops") == [["submit_async"], ["mesh_loader_get"], ["post_to_app"], ["dispose_mesh"], ["assign_mesh"]]
	var rn: Dictionary = state.source_planet_reload_mesh_async_state(false, null, new_mesh)
	proof["planet_reload_mesh_async_null_mesh"] = rn.get("ops") == [["submit_async"], ["mesh_loader_get"], ["post_to_app"], ["assign_mesh"]]
	proof["planet_reload_mesh_async_identity"] = is_same(rd.get("mesh"), new_mesh) and is_same(rn.get("mesh"), new_mesh)
	proof["planet_reload_mesh_async_op_order"] = rd.get("ops")[0] == ["submit_async"] and rd.get("ops")[4] == ["assign_mesh"]
	var rhn: Dictionary = state.source_planet_reload_mesh_async_state(true, null, new_mesh)
	proof["planet_reload_mesh_async_headless_keeps_null"] = rhn.get("mesh") == null and rhn.get("ops") == []
	var rnn: Dictionary = state.source_planet_reload_mesh_async_state(false, old_mesh, null)
	proof["planet_reload_mesh_async_new_mesh_null"] = rnn.get("mesh") == null and rnn.get("ops").size() == 5
	proof["planet_reload_mesh_async_submit_first"] = rn.get("ops")[1] == ["mesh_loader_get"] and rn.get("ops")[2] == ["post_to_app"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetReloadMeshAsyncProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
