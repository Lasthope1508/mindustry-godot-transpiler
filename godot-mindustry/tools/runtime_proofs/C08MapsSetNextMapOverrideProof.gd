extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Maps.setNextMapOverride(Map) (N2699): core/src/mindustry/maps/Maps.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var map_token: Dictionary = {"id": "m1"}
	var st: Dictionary = {"next_map_override": null, "shuffler": "s1"}
	var r: Dictionary = state.source_maps_set_next_map_override_state(map_token, st)
	proof["map_stored"] = st.get("next_map_override") == map_token
	proof["map_identity"] = is_same(r.get("next_map_override"), map_token)
	proof["state_identity"] = is_same(r.get("state"), st)
	proof["other_field_kept"] = st.get("shuffler") == "s1"
	proof["null_clears"] = state.source_maps_set_next_map_override_state(null, st).get("next_map_override") == null and st.get("next_map_override") == null
	proof["two_keys"] = r.size() == 2
	proof["overwrite"] = state.source_maps_set_next_map_override_state("m2", st).get("next_map_override") == "m2"
	proof["state_size_kept"] = st.size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapsSetNextMapOverrideProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
