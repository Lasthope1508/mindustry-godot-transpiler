extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Maps.setMapProvider(MapProvider) (N2699): core/src/mindustry/maps/Maps.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var provider: Dictionary = {"id": "p1"}
	var st: Dictionary = {"shuffler": null, "shuffle_mode": "all"}
	var r: Dictionary = state.source_maps_set_map_provider_state(provider, st)
	proof["provider_stored"] = st.get("shuffler") == provider
	proof["provider_identity"] = is_same(r.get("shuffler"), provider)
	proof["state_identity"] = is_same(r.get("state"), st)
	proof["other_field_kept"] = st.get("shuffle_mode") == "all"
	proof["null_clears"] = state.source_maps_set_map_provider_state(null, st).get("shuffler") == null and st.get("shuffler") == null
	proof["two_keys"] = r.size() == 2
	proof["overwrite"] = state.source_maps_set_map_provider_state("p2", st).get("shuffler") == "p2"
	proof["state_size_kept"] = st.size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapsSetMapProviderProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
