extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ModListing.toString() (N2627):
	# ModListing.toString() (ModListing.java:11-24):
	#     public String toString(){
	#         return "ModListing{" +
	#         "repo='" + repo + '\'' +
	#         ", name='" + name + '\'' +
	#         ", internalName='" + internalName + '\'' +
	#         ", author='" + author + '\'' +
	#         ", lastUpdated='" + lastUpdated + '\'' +
	#         ", description='" + description + '\'' +
	#         ", minGameVersion='" + minGameVersion + '\'' +
	#         ", hasScripts=" + hasScripts +
	#         ", hasJava=" + hasJava +
	#         ", stars=" + stars +
	#         '}';
	#     }
	# TRAP (bools as "true"/"false"): Java prints booleans as
	# "true"/"false"; GD str(bool) does the same.

	var result: Dictionary = state.source_mod_listing_to_string_state("my-mod", "My Mod", "my-mod", "Ada", "2026-12-08", "A test mod", "154.2", true, false, 42)
	var text: String = result.get("to_string")

	# The string opens with the class name and brace.
	proof["to_string_starts_with_mod_listing"] = text.begins_with("ModListing{")

	# The repo field is quoted with single quotes.
	proof["to_string_contains_repo"] = text.contains("repo='my-mod'")

	# Every string field appears in Java order.
	proof["to_string_contains_all_fields"] = text.contains("name='My Mod'") and text.contains("internalName='my-mod'") and text.contains("author='Ada'") and text.contains("lastUpdated='2026-12-08'") and text.contains("description='A test mod'") and text.contains("minGameVersion='154.2'")

	# The booleans print lowercase and the star count prints as an int.
	proof["to_string_contains_bools_and_stars"] = text.contains("hasScripts=true") and text.contains("hasJava=false") and text.contains("stars=42")

	# The string closes with a brace.
	proof["to_string_ends_with_brace"] = text.ends_with("}")

	# The full string matches the Java concatenation exactly.
	proof["to_string_exact_full"] = text == "ModListing{repo='my-mod', name='My Mod', internalName='my-mod', author='Ada', lastUpdated='2026-12-08', description='A test mod', minGameVersion='154.2', hasScripts=true, hasJava=false, stars=42}"

	# The value is a real String, not an int.
	proof["to_string_returns_string"] = typeof(text) == TYPE_STRING

	# The result carries exactly the one envelope key.
	proof["to_string_one_key_envelope"] = result.size() == 1 and result.has("to_string")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModListingToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
