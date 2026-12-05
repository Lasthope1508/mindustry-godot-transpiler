extends Node

const map_state := preload("res://src/game/SourceMapState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Map.tag(String) (N2589):
	# Map.tag(String) (Map.java:152-154):
	#     public String tag(String name){
	#         return hasTag(name) ? tags.get(name) : Core.bundle.get("unknown", "unknown");
	#     }
	# Delegates into hasTag(name); the fallback
	# is the PRECOMPUTED unknown_text input --
	# the bundle VALUE "Unknown"
	# (bundle.properties:456), never the
	# lowercase bundle KEY "unknown". The proof
	# drives the function with synthetic frames
	# (no live game state) and pins the present
	# value, the fallback, and that tag() uses
	# the key it is given.

	# Present value is returned as-is.
	proof["tag_present_returns_value"] = map_state.source_map_tag_state("name", {"name": "My Map"}, "Unknown").get("tag") == "My Map"

	# Missing key falls back to "Unknown".
	proof["tag_missing_returns_unknown"] = map_state.source_map_tag_state("name", {}, "Unknown").get("tag") == "Unknown"

	# Empty value falls back to "Unknown".
	proof["tag_empty_returns_unknown"] = map_state.source_map_tag_state("name", {"name": ""}, "Unknown").get("tag") == "Unknown"

	# Whitespace-only value falls back to "Unknown".
	proof["tag_whitespace_returns_unknown"] = map_state.source_map_tag_state("name", {"name": "  \t "}, "Unknown").get("tag") == "Unknown"

	# tag() uses the key it is given: asking
	# for "author" returns the author value,
	# not the name value.
	proof["tag_uses_given_key"] = map_state.source_map_tag_state("author", {"name": "My Map", "author": "Someone"}, "Unknown").get("tag") == "Someone"

	# The result carries exactly the one envelope key.
	var result: Dictionary = map_state.source_map_tag_state("name", {"name": "My Map"}, "Unknown")
	proof["tag_returns_one_key_envelope"] = result.size() == 1 and result.has("tag")

	# The value is a real String, not a Dictionary.
	proof["tag_returns_string"] = typeof(result.get("tag")) == TYPE_STRING

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = map_state.source_map_tag_state("name", {"name": "My Map"}, "Unknown")
	proof["tag_deterministic"] = again == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapTagProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
