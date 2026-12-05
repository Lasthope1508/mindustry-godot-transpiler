extends Node

const map_state := preload("res://src/game/SourceMapState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Map.hasTag(String) (N2589):
	# Map.hasTag(String) (Map.java:156-158):
	#     public boolean hasTag(String name){
	#         return tags.containsKey(name) && !tags.get(name).trim().isEmpty();
	#     }
	# True exactly when the key exists AND its
	# value is not empty after trimming
	# whitespace from both ends. Java
	# short-circuits on &&, so .trim() only runs
	# when the key exists; GD `and`
	# short-circuits the same way, so
	# strip_edges() never runs on a missing key.
	# The proof drives the function with
	# synthetic frames (no live game state) and
	# pins the full truth table of present /
	# missing / empty / whitespace-only values,
	# plus that the result is a real bool
	# (TYPE_BOOL -- the N2583 lesson: bool !=
	# int is a script error in GDScript 4.6, so
	# the check uses typeof, never `!= 0`).

	# Present non-empty value is true.
	proof["has_tag_present_value_true"] = map_state.source_map_has_tag_state("name", {"name": "My Map"}).get("has_tag") == true

	# Missing key is false.
	proof["has_tag_missing_false"] = map_state.source_map_has_tag_state("name", {}).get("has_tag") == false

	# Empty value is false.
	proof["has_tag_empty_false"] = map_state.source_map_has_tag_state("name", {"name": ""}).get("has_tag") == false

	# Whitespace-only value is false.
	proof["has_tag_whitespace_false"] = map_state.source_map_has_tag_state("name", {"name": "  \t "}).get("has_tag") == false

	# hasTag() checks the key it is given: an
	# unrelated present key does not make it
	# true.
	proof["has_tag_other_key_false"] = map_state.source_map_has_tag_state("author", {"name": "My Map"}).get("has_tag") == false

	# The result carries exactly the one envelope key.
	var result: Dictionary = map_state.source_map_has_tag_state("name", {"name": "My Map"})
	proof["has_tag_returns_one_key_envelope"] = result.size() == 1 and result.has("has_tag")

	# The value is a real bool, not an int.
	proof["has_tag_returns_bool"] = typeof(result.get("has_tag")) == TYPE_BOOL

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = map_state.source_map_has_tag_state("name", {"name": "My Map"})
	proof["has_tag_deterministic"] = again == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapHasTagProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
