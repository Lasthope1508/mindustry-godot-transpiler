extends Node

const map_state := preload("res://src/game/SourceMapState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Map.description() (N2589):
	# Map.description() (Map.java:136-138):
	#     public String description(){
	#         return tag("description");
	#     }
	# A pure delegate into tag("description")
	# (Map.java:152-154), which falls back to
	# the precomputed bundle value "Unknown"
	# (bundle.properties:456) when the
	# "description" tag is missing, empty or
	# whitespace-only. The proof drives the
	# function with synthetic frames (no live
	# game state) and pins the present value,
	# the fallback, and that description() uses
	# its own "description" key.

	# Present value is returned as-is.
	proof["description_present_returns_value"] = map_state.source_map_description_state({"description": "A map"}, "Unknown").get("description") == "A map"

	# Missing key falls back to "Unknown".
	proof["description_missing_returns_unknown"] = map_state.source_map_description_state({}, "Unknown").get("description") == "Unknown"

	# Empty value falls back to "Unknown".
	proof["description_empty_returns_unknown"] = map_state.source_map_description_state({"description": ""}, "Unknown").get("description") == "Unknown"

	# Whitespace-only value falls back to "Unknown".
	proof["description_whitespace_returns_unknown"] = map_state.source_map_description_state({"description": "   "}, "Unknown").get("description") == "Unknown"

	# description() uses its own "description"
	# key: tags with name/author but no
	# "description" still fall back (no key
	# mix-up).
	proof["description_uses_own_key"] = map_state.source_map_description_state({"name": "My Map", "author": "Someone"}, "Unknown").get("description") == "Unknown"

	# The result carries exactly the one envelope key.
	var result: Dictionary = map_state.source_map_description_state({"description": "A map"}, "Unknown")
	proof["description_returns_one_key_envelope"] = result.size() == 1 and result.has("description")

	# The value is a real String, not a Dictionary.
	proof["description_returns_string"] = typeof(result.get("description")) == TYPE_STRING

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = map_state.source_map_description_state({"description": "A map"}, "Unknown")
	proof["description_deterministic"] = again == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapDescriptionProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
