extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Maps.getNextMap(Gamemode, Map) (N2679):
	# core/src/mindustry/maps/Maps.java:74-83
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var result: Dictionary = state.source_maps_get_next_map_state("override_map", true, "shuffler_map", "mode_map")
	proof["get_next_map_override_wins"] = result.get("next_map") == "override_map"
	proof["get_next_map_override_cleared"] = result.get("next_map_override") == null
	proof["get_next_map_shuffler_wins"] = state.source_maps_get_next_map_state(null, true, "shuffler_map", "mode_map").get("next_map") == "shuffler_map"
	proof["get_next_map_shuffle_mode_fallback"] = state.source_maps_get_next_map_state(null, false, "shuffler_map", "mode_map").get("next_map") == "mode_map"
	var null_shuffler: Dictionary = state.source_maps_get_next_map_state(null, true, null, "mode_map")
	proof["get_next_map_null_shuffler_result"] = null_shuffler.has("next_map") and null_shuffler.get("next_map") == null
	var null_mode: Dictionary = state.source_maps_get_next_map_state(null, false, "shuffler_map", null)
	proof["get_next_map_null_mode_result"] = null_mode.has("next_map") and null_mode.get("next_map") == null
	proof["get_next_map_cleared_on_fallback"] = state.source_maps_get_next_map_state(null, false, "shuffler_map", "mode_map").get("next_map_override") == null
	proof["get_next_map_two_key_envelope"] = result.size() == 2 and result.has("next_map") and result.has("next_map_override")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapsGetNextMapProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
