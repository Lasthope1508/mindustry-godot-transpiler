extends Node

const map_state := preload("res://src/game/SourceMapState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Map.getSteamID() (N2590):
	# Map.getSteamID() (Map.java:161-163):
	#     public String getSteamID(){
	#         return tags.get("steamid");
	#     }
	# A pure raw lookup: no hasTag guard, no
	# fallback -- Java tags.get("steamid")
	# returns null when the key is absent, and GD
	# Dictionary.get("steamid") returns null the
	# same way. The tags key is the lowercase one
	# word "steamid" -- never snaked to "steam_id"
	# on the tags-key side. The proof drives the
	# function with synthetic frames (no live game
	# state) and pins the present value, null on a
	# missing key, and that an empty value comes
	# back empty (no fallback -- this is NOT
	# tag()).

	# Present value is returned as-is.
	proof["steam_id_present_returns_value"] = map_state.source_map_get_steam_id_state({"steamid": "12345"}).get("steam_id") == "12345"

	# Missing key returns null (no fallback).
	proof["steam_id_missing_returns_null"] = map_state.source_map_get_steam_id_state({}).get("steam_id") == null

	# The result carries exactly the one envelope key.
	var result: Dictionary = map_state.source_map_get_steam_id_state({"steamid": "12345"})
	proof["steam_id_returns_one_key_envelope"] = result.size() == 1 and result.has("steam_id")

	# The present value is a real String.
	proof["steam_id_present_returns_string"] = typeof(result.get("steam_id")) == TYPE_STRING

	# The missing-key value is a real nil, not an
	# empty String and not the "Unknown" fallback.
	var missing: Dictionary = map_state.source_map_get_steam_id_state({})
	proof["steam_id_missing_returns_nil"] = typeof(missing.get("steam_id")) == TYPE_NIL

	# getSteamID() reads the "steamid" key: a tags
	# Dictionary with the snaked "steam_id" key (or
	# only other keys) still returns null.
	proof["steam_id_uses_steamid_key"] = map_state.source_map_get_steam_id_state({"steam_id": "999", "name": "My Map"}).get("steam_id") == null

	# An empty value comes back empty as-is: unlike
	# tag(), getSteamID() applies no fallback.
	proof["steam_id_empty_returns_empty"] = map_state.source_map_get_steam_id_state({"steamid": ""}).get("steam_id") == ""

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = map_state.source_map_get_steam_id_state({"steamid": "12345"})
	proof["steam_id_deterministic"] = again == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapGetSteamIDProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
