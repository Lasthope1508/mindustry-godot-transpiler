extends Node

const maps_state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Maps.getShuffleMode() (N2588):
	# Maps.getShuffleMode() (Maps.java:55-57):
	#     public ShuffleMode getShuffleMode(){
	#         return shuffleMode;
	#     }
	# A single pure accessor on the field
	# `private ShuffleMode shuffleMode =
	# ShuffleMode.all;` (Maps.java:48). The
	# frame passes the precomputed enum name
	# as a String, and the function returns
	# "ShuffleMode." + name. The proof drives
	# the function with synthetic frames (no
	# live game state) and pins all 4 enum
	# values. TRAP (live lambdas): each
	# ShuffleMode value carries a MapProvider
	# lambda (Maps.java:493-497) -- live map
	# selection, NOT ported; only this field
	# accessor is.

	# none maps to the qualified name.
	proof["shuffle_mode_none_returns_shuffle_mode_none"] = maps_state.source_maps_get_shuffle_mode_state("none").get("shuffle_mode") == "ShuffleMode.none"

	# all maps to the qualified name (also the
	# field default, Maps.java:48).
	proof["shuffle_mode_all_returns_shuffle_mode_all"] = maps_state.source_maps_get_shuffle_mode_state("all").get("shuffle_mode") == "ShuffleMode.all"

	# custom maps to the qualified name.
	proof["shuffle_mode_custom_returns_shuffle_mode_custom"] = maps_state.source_maps_get_shuffle_mode_state("custom").get("shuffle_mode") == "ShuffleMode.custom"

	# builtin maps to the qualified name.
	proof["shuffle_mode_builtin_returns_shuffle_mode_builtin"] = maps_state.source_maps_get_shuffle_mode_state("builtin").get("shuffle_mode") == "ShuffleMode.builtin"

	# The result carries exactly the one envelope key.
	var result: Dictionary = maps_state.source_maps_get_shuffle_mode_state("all")
	proof["shuffle_mode_returns_one_key_envelope"] = result.size() == 1 and result.has("shuffle_mode")

	# The value is a real String, not an enum
	# value (GD has no Java enum here).
	proof["shuffle_mode_returns_string"] = typeof(result.get("shuffle_mode")) == TYPE_STRING

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = maps_state.source_maps_get_shuffle_mode_state("all")
	proof["shuffle_mode_deterministic"] = again == result

	# The result carries the shuffle_mode key.
	proof["shuffle_mode_result_has_shuffle_mode_key"] = result.has("shuffle_mode")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapsGetShuffleModeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
