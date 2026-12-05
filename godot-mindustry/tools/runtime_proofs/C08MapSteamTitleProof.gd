extends Node

const map_state := preload("res://src/game/SourceMapState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Map.steamTitle() (N2590):
	# Map.steamTitle() (Map.java:192-194):
	#     public String steamTitle(){
	#         return name();
	#     }
	# A pure delegate into name()
	# (Map.java:128-130, N2589), which falls back
	# to the precomputed bundle value "Unknown"
	# (bundle.properties:456) when the "name" tag
	# is missing, empty or whitespace-only. The
	# proof drives the function with synthetic
	# frames (no live game state) and pins the
	# present name value, the fallback, and that
	# steamTitle() uses the "name" key (not
	# description).

	# Present name value is returned as-is.
	proof["steam_title_present_returns_name"] = map_state.source_map_steam_title_state({"name": "My Map"}, "Unknown").get("steam_title") == "My Map"

	# Missing key falls back to "Unknown".
	proof["steam_title_missing_returns_unknown"] = map_state.source_map_steam_title_state({}, "Unknown").get("steam_title") == "Unknown"

	# Empty value falls back to "Unknown".
	proof["steam_title_empty_returns_unknown"] = map_state.source_map_steam_title_state({"name": ""}, "Unknown").get("steam_title") == "Unknown"

	# Whitespace-only value falls back to "Unknown".
	proof["steam_title_whitespace_returns_unknown"] = map_state.source_map_steam_title_state({"name": "   "}, "Unknown").get("steam_title") == "Unknown"

	# steamTitle() uses the "name" key: tags with
	# description/author but no "name" still fall
	# back (no key mix-up).
	proof["steam_title_uses_name_key"] = map_state.source_map_steam_title_state({"author": "Someone", "description": "Desc"}, "Unknown").get("steam_title") == "Unknown"

	# The result carries exactly the one envelope key.
	var result: Dictionary = map_state.source_map_steam_title_state({"name": "My Map"}, "Unknown")
	proof["steam_title_returns_one_key_envelope"] = result.size() == 1 and result.has("steam_title")

	# The value is a real String, not a Dictionary.
	proof["steam_title_returns_string"] = typeof(result.get("steam_title")) == TYPE_STRING

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = map_state.source_map_steam_title_state({"name": "My Map"}, "Unknown")
	proof["steam_title_deterministic"] = again == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapSteamTitleProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
