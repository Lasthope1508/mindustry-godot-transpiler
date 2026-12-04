extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Planet.getContentType() (N2582):
	# Planet.getContentType() (Planet.java:525-527):
	#     @Override
	#     public ContentType getContentType(){
	#         return ContentType.planet;
	#     }
	# on `public class Planet extends UnlockableContent`
	# (Planet.java:31). One line, returns the constant
	# enum ContentType.planet. The proof calls the pure
	# function with no inputs (no live tick, no game
	# state): the enum is modeled by its qualified Java
	# name string (the N1319/N2493 precedent:
	# Block.getContentType() returns the block constant,
	# TeamEntry.getContentType() returns the team
	# constant). ContentType.planet is the
	# enum constant with folderName "planets" and
	# contentClass Planet.class (ContentType.java:24).
	# This slice ports ONLY getContentType: it does not
	# touch isHidden() (returns the constant true, a
	# spare) right before it or visible() (a spare)
	# right after it in the file.

	# The value is exactly "ContentType.planet" --
	# the enum constant name, case-sensitive.
	var result: Dictionary = registry_state.source_planet_get_content_type_state()
	proof["content_type_is_planet"] = result.get("content_type") == "ContentType.planet"

	# The result carries exactly the one envelope key.
	proof["content_type_returns_only_one_key"] = result.size() == 1 and result.has("content_type")

	# The value is a non-empty String, not a null or
	# a number.
	var value: Variant = result.get("content_type")
	proof["content_type_is_string"] = typeof(value) == TYPE_STRING and (value as String).length() > 0

	# TRAP: the generic signature line `public
	# ContentType getContentType(){` is shared with
	# N1319 Block.getContentType() -- a different
	# class returning a different enum value. This
	# slice must return planet, not sector (the
	# ordinal neighbour below it). Do not confuse
	# this with ContentLoader.planet(String) /
	# planets() -- those are lookups, already ported
	# (N2573/N2576); this is the Planet class method.
	proof["content_type_not_sector"] = result.get("content_type") != "ContentType.sector"

	# TRAP: ContentType.error is another sibling enum
	# value in the same enum -- the function must
	# not return a neighbouring constant (error is
	# the N2582 bundle sibling).
	proof["content_type_not_error"] = result.get("content_type") != "ContentType.error"

	# The value is a qualified enum name: the
	# "ContentType." prefix plus the bare constant
	# name "planet".
	var text: String = result.get("content_type", "")
	proof["content_type_qualified_name"] = text.begins_with("ContentType.") and text.trim_prefix("ContentType.") == "planet"

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = registry_state.source_planet_get_content_type_state()
	proof["content_type_deterministic"] = again == result

	# The value is a bare enum constant name: no
	# spaces, no extra dots, no parentheses.
	var suffix: String = text.trim_prefix("ContentType.")
	proof["content_type_is_enum_constant"] = text.begins_with("ContentType.") and not suffix.contains(" ") and not suffix.contains(".") and not suffix.contains("(")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetGetContentTypeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
