extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Planet.removeContent() (N2704, core/src/mindustry/type/Planet.java)
	var children: Array = [{"name": "a", "orbit_radius": 10.0, "total_radius": 2.0}, {"name": "self", "orbit_radius": 30.0, "total_radius": 5.0}, {"name": "b", "orbit_radius": 4.0, "total_radius": 1.0}]
	var r: Dictionary = state.source_planet_remove_content_state(true, children, "self", 8.0, true, false)
	proof["planet_remove_content_child_removed"] = r.get("children").size() == 2 and r.get("children")[0].get("name") == "a" and r.get("children")[1].get("name") == "b"
	proof["planet_remove_content_total_radius"] = r.get("total_radius") == 12.0
	proof["planet_remove_content_disposed"] = r.get("mesh_disposed") == true and r.get("cloud_mesh_disposed") == false
	var orphan: Dictionary = state.source_planet_remove_content_state(false, children, "self", 8.0, true, true)
	proof["planet_remove_content_no_parent"] = orphan.get("children").size() == 3 and orphan.get("mesh_disposed") == false and orphan.get("cloud_mesh_disposed") == false and orphan.get("total_radius") == 8.0
	proof["planet_remove_content_no_mesh"] = state.source_planet_remove_content_state(true, children, "self", 8.0, false, false).get("mesh_disposed") == false
	proof["planet_remove_content_input_not_mutated"] = children.size() == 3
	proof["planet_remove_content_result_keys"] = r.size() == 4 and r.has("children")
	proof["planet_remove_content_deterministic"] = state.source_planet_remove_content_state(true, children, "self", 8.0, true, false).get("total_radius") == 12.0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetRemoveContentProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
