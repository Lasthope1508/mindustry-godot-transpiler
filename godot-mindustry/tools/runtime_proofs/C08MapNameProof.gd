extends Node

const map_state := preload("res://src/game/SourceMapState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Map.name() (N2589):
	# Map.name() (Map.java:128-130):
	#     public String name(){
	#         return tag("name");
	#     }
	# A pure delegate into tag("name")
	# (Map.java:152-154), which falls back to
	# the precomputed bundle value "Unknown"
	# (bundle.properties:456) when the "name"
	# tag is missing, empty or whitespace-only.
	# The proof drives the function with
	# synthetic frames (no live game state) and
	# pins the present value, the fallback, and
	# that name() uses its own "name" key.

	# Present value is returned as-is.
	proof["name_present_returns_value"] = map_state.source_map_name_state({"name": "My Map"}, "Unknown").get("name") == "My Map"

	# Missing key falls back to "Unknown".
	proof["name_missing_returns_unknown"] = map_state.source_map_name_state({}, "Unknown").get("name") == "Unknown"

	# Empty value falls back to "Unknown".
	proof["name_empty_returns_unknown"] = map_state.source_map_name_state({"name": ""}, "Unknown").get("name") == "Unknown"

	# Whitespace-only value falls back to "Unknown".
	proof["name_whitespace_returns_unknown"] = map_state.source_map_name_state({"name": "   "}, "Unknown").get("name") == "Unknown"

	# name() uses its own "name" key: tags with
	# author/description but no "name" still
	# fall back (no key mix-up).
	proof["name_uses_own_key"] = map_state.source_map_name_state({"author": "Someone", "description": "Desc"}, "Unknown").get("name") == "Unknown"

	# The result carries exactly the one envelope key.
	var result: Dictionary = map_state.source_map_name_state({"name": "My Map"}, "Unknown")
	proof["name_returns_one_key_envelope"] = result.size() == 1 and result.has("name")

	# The value is a real String, not a Dictionary.
	proof["name_returns_string"] = typeof(result.get("name")) == TYPE_STRING

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = map_state.source_map_name_state({"name": "My Map"}, "Unknown")
	proof["name_deterministic"] = again == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapNameProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
