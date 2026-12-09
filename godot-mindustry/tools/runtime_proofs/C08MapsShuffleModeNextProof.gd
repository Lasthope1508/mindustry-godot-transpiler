extends Node

const maps_state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Maps.ShuffleMode.next(Gamemode, Map) (N2629):
	# Maps.ShuffleMode.next(Gamemode, Map) (Maps.java:521-522):
	#     public Map next(Gamemode mode, @Nullable Map previous){
	#         return provider.next(mode, previous);
	# The proof drives the pure function with
	# synthetic frames (no live tick, no game
	# state). The shuffle itself is never
	# modeled -- the chosen map is precomputed.

	# A chosen map name passes through unchanged.
	proof["next_returns_chosen_name"] = maps_state.source_maps_shuffle_mode_next_state("erekir").get("next") == "erekir"

	# Null (no map chosen) passes through as null.
	proof["next_returns_null_when_none"] = maps_state.source_maps_shuffle_mode_next_state(null).get("next") == null

	# An int map id passes through unchanged.
	proof["next_returns_int_id"] = maps_state.source_maps_shuffle_mode_next_state(7).get("next") == 7

	# An empty name passes through unchanged.
	proof["next_returns_empty_name"] = maps_state.source_maps_shuffle_mode_next_state("").get("next") == ""

	# The function reads no state, so repeated calls
	# agree exactly.
	var result: Dictionary = maps_state.source_maps_shuffle_mode_next_state("erekir")
	var again: Dictionary = maps_state.source_maps_shuffle_mode_next_state("erekir")
	proof["next_deterministic"] = again == result

	# Different inputs give different outputs.
	proof["next_distinct_inputs"] = maps_state.source_maps_shuffle_mode_next_state("erekir").get("next") != maps_state.source_maps_shuffle_mode_next_state("serpulo").get("next")

	# The result carries the next key.
	proof["next_result_has_key"] = result.has("next")

	# The result carries exactly the one envelope key.
	proof["next_result_single_key"] = result.size() == 1 and result.has("next")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapsShuffleModeNextProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
