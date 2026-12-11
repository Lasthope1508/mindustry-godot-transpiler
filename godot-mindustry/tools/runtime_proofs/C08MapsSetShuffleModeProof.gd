extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Maps.setShuffleMode(ShuffleMode) (N2699): core/src/mindustry/maps/Maps.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var st: Dictionary = {"shuffle_mode": "all", "maps": [1]}
	var r: Dictionary = state.source_maps_set_shuffle_mode_state("custom", st)
	proof["mode_stored"] = r.get("shuffle_mode") == "custom" and st.get("shuffle_mode") == "custom"
	proof["state_identity"] = is_same(r.get("state"), st)
	proof["other_field_kept"] = st.get("maps") == [1]
	proof["overwrite"] = state.source_maps_set_shuffle_mode_state("none", st).get("shuffle_mode") == "none"
	proof["two_keys"] = r.size() == 2
	proof["mode_is_string"] = typeof(r.get("shuffle_mode")) == TYPE_STRING
	proof["empty_mode_stored"] = state.source_maps_set_shuffle_mode_state("", st).get("shuffle_mode") == ""
	proof["state_size_kept"] = st.size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapsSetShuffleModeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
