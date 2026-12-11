extends Node

const state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- FogControl.getDiscovered(Team) (N2692): core/src/mindustry/game/FogControl.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var fog: Dictionary = {1: {"static_data": [true, false, true], "read": [false]}, 2: {"static_data": [false, true], "read": [true]}}
	var present: Dictionary = state.source_fog_control_get_discovered_state(fog, true, 1)
	proof["get_discovered_present"] = present.get("static_data") == [true, false, true]
	proof["get_discovered_identity"] = is_same(present.get("static_data"), fog[1].get("static_data"))
	proof["get_discovered_fog_null"] = state.source_fog_control_get_discovered_state(fog, false, 1).get("static_data") == null
	proof["get_discovered_team_missing"] = state.source_fog_control_get_discovered_state(fog, true, 7).get("static_data") == null
	proof["get_discovered_empty_fog"] = state.source_fog_control_get_discovered_state({}, true, 1).get("static_data") == null
	proof["get_discovered_input_unmutated"] = fog.size() == 2 and fog[1].get("static_data") == [true, false, true]
	proof["get_discovered_second_team"] = state.source_fog_control_get_discovered_state(fog, true, 2).get("static_data") == [false, true]
	proof["get_discovered_one_key"] = present.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FogControlGetDiscoveredProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
