extends Node

const map_state := preload("res://src/game/SourceMapState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Map.steamDescription() (N2590):
	# Map.steamDescription() (Map.java:197-199):
	#     public String steamDescription(){
	#         return description();
	#     }
	# A pure delegate into description()
	# (Map.java:136-138, N2589), which falls back
	# to the precomputed bundle value "Unknown"
	# (bundle.properties:456) when the
	# "description" tag is missing, empty or
	# whitespace-only. The proof drives the
	# function with synthetic frames (no live game
	# state) and pins the present description
	# value, the fallback, and that
	# steamDescription() uses the "description"
	# key (not name).

	# Present description value is returned as-is.
	proof["steam_description_present_returns_description"] = map_state.source_map_steam_description_state({"description": "A fine map"}, "Unknown").get("steam_description") == "A fine map"

	# Missing key falls back to "Unknown".
	proof["steam_description_missing_returns_unknown"] = map_state.source_map_steam_description_state({}, "Unknown").get("steam_description") == "Unknown"

	# Empty value falls back to "Unknown".
	proof["steam_description_empty_returns_unknown"] = map_state.source_map_steam_description_state({"description": ""}, "Unknown").get("steam_description") == "Unknown"

	# Whitespace-only value falls back to "Unknown".
	proof["steam_description_whitespace_returns_unknown"] = map_state.source_map_steam_description_state({"description": "   "}, "Unknown").get("steam_description") == "Unknown"

	# steamDescription() uses the "description"
	# key: tags with name/author but no
	# "description" still fall back (no key
	# mix-up).
	proof["steam_description_uses_description_key"] = map_state.source_map_steam_description_state({"name": "My Map", "author": "Someone"}, "Unknown").get("steam_description") == "Unknown"

	# The result carries exactly the one envelope key.
	var result: Dictionary = map_state.source_map_steam_description_state({"description": "A fine map"}, "Unknown")
	proof["steam_description_returns_one_key_envelope"] = result.size() == 1 and result.has("steam_description")

	# The value is a real String, not a Dictionary.
	proof["steam_description_returns_string"] = typeof(result.get("steam_description")) == TYPE_STRING

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = map_state.source_map_steam_description_state({"description": "A fine map"}, "Unknown")
	proof["steam_description_deterministic"] = again == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapSteamDescriptionProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
