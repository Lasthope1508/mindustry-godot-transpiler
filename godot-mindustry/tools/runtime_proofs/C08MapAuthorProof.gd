extends Node

const map_state := preload("res://src/game/SourceMapState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Map.author() (N2589):
	# Map.author() (Map.java:132-134):
	#     public String author(){
	#         return tag("author");
	#     }
	# A pure delegate into tag("author")
	# (Map.java:152-154), which falls back to
	# the precomputed bundle value "Unknown"
	# (bundle.properties:456) when the "author"
	# tag is missing, empty or whitespace-only.
	# The proof drives the function with
	# synthetic frames (no live game state) and
	# pins the present value, the fallback, and
	# that author() uses its own "author" key.

	# Present value is returned as-is.
	proof["author_present_returns_value"] = map_state.source_map_author_state({"author": "Someone"}, "Unknown").get("author") == "Someone"

	# Missing key falls back to "Unknown".
	proof["author_missing_returns_unknown"] = map_state.source_map_author_state({}, "Unknown").get("author") == "Unknown"

	# Empty value falls back to "Unknown".
	proof["author_empty_returns_unknown"] = map_state.source_map_author_state({"author": ""}, "Unknown").get("author") == "Unknown"

	# Whitespace-only value falls back to "Unknown".
	proof["author_whitespace_returns_unknown"] = map_state.source_map_author_state({"author": "   "}, "Unknown").get("author") == "Unknown"

	# author() uses its own "author" key: tags
	# with name/description but no "author"
	# still fall back (no key mix-up).
	proof["author_uses_own_key"] = map_state.source_map_author_state({"name": "My Map", "description": "Desc"}, "Unknown").get("author") == "Unknown"

	# The result carries exactly the one envelope key.
	var result: Dictionary = map_state.source_map_author_state({"author": "Someone"}, "Unknown")
	proof["author_returns_one_key_envelope"] = result.size() == 1 and result.has("author")

	# The value is a real String, not a Dictionary.
	proof["author_returns_string"] = typeof(result.get("author")) == TYPE_STRING

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = map_state.source_map_author_state({"author": "Someone"}, "Unknown")
	proof["author_deterministic"] = again == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapAuthorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
