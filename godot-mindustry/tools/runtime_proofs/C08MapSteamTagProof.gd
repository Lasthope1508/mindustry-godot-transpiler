extends Node

const map_state := preload("res://src/game/SourceMapState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Map.steamTag() (N2590):
	# Map.steamTag() (Map.java:202-204):
	#     public String steamTag(){
	#         return "map";
	#     }
	# A trivial-default constant: the Steam
	# publish tag is always "map". The function
	# takes no params (the N2486 zero-param
	# precedent). The proof calls the pure
	# function with no inputs (no live tick, no
	# game state) and pins the constant. TRAP
	# (do not invent an input): the constant
	# needs no frame value. This slice ports ONLY
	# steamTag: it does not touch getSteamID() /
	# steamTitle() / steamDescription() (the other
	# three N2590 methods).

	# The value is exactly the constant "map".
	var result: Dictionary = map_state.source_map_steam_tag_state()
	proof["steam_tag_returns_map"] = result.get("steam_tag") == "map"

	# The result carries exactly the one envelope key.
	proof["steam_tag_returns_one_key_envelope"] = result.size() == 1 and result.has("steam_tag")

	# The value is a real String, not a Dictionary.
	proof["steam_tag_returns_string"] = typeof(result.get("steam_tag")) == TYPE_STRING

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = map_state.source_map_steam_tag_state()
	proof["steam_tag_deterministic"] = again == result

	# A further call agrees as well -- the function
	# keeps no state between calls.
	var third: Dictionary = map_state.source_map_steam_tag_state()
	proof["steam_tag_stateless_across_calls"] = third == result

	# The result carries the steam_tag key.
	proof["steam_tag_result_has_steam_tag_key"] = result.has("steam_tag")

	# The constant is lowercase "map".
	proof["steam_tag_is_lowercase"] = result.get("steam_tag") == result.get("steam_tag").to_lower()

	# The value is never empty.
	proof["steam_tag_not_empty"] = result.get("steam_tag") != ""

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapSteamTagProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
