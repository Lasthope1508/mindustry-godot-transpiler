extends Node

const state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- FogControl.data(Team) (N2718): core/src/mindustry/game/FogControl.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var entry: Dictionary = {"static_data": [true, false], "read": [false, true], "write": [true, true]}
	var other: Dictionary = {"static_data": [], "read": [], "write": []}
	var fog: Dictionary = {1: entry, 2: other, 3: {}}
	proof["data_fog_null"] = state.source_fog_control_data_state(fog, false, 1).get("data") == null
	proof["data_team_absent"] = state.source_fog_control_data_state(fog, true, 7).get("data") == null
	proof["data_present"] = state.source_fog_control_data_state(fog, true, 1).get("data") == entry
	proof["data_identity"] = is_same(state.source_fog_control_data_state(fog, true, 1).get("data"), entry)
	proof["data_fields"] = state.source_fog_control_data_state(fog, true, 1).get("data").get("read") == [false, true] and state.source_fog_control_data_state(fog, true, 1).get("data").get("write") == [true, true]
	proof["data_empty_entry"] = state.source_fog_control_data_state(fog, true, 3).get("data") != null and state.source_fog_control_data_state(fog, true, 3).get("data").is_empty()
	proof["data_other_team"] = is_same(state.source_fog_control_data_state(fog, true, 2).get("data"), other) and not is_same(state.source_fog_control_data_state(fog, true, 2).get("data"), entry)
	proof["data_negative_id_frame_null"] = state.source_fog_control_data_state(fog, true, -1).get("data") == null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FogControlDataProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
