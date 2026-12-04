extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnitType.getContentType() (N2581):
	# UnitType.getContentType() (UnitType.java:1454-1456):
	#     @Override
	#     public ContentType getContentType(){
	#         return ContentType.unit;
	#     }
	# on `public class UnitType extends UnlockableContent
	# implements Senseable` (UnitType.java:43). One line,
	# returns the constant enum ContentType.unit. The
	# proof calls the pure function with no inputs (no
	# live tick, no game state): the enum is modeled
	# by its qualified Java name string (the N1319/N2493
	# precedent: Block.getContentType() returns
	# "ContentType.block", TeamEntry.getContentType()
	# returns "ContentType.team"). ContentType.unit is
	# the enum constant with folderName "units" and
	# contentClass UnitType.class (ContentType.java:17).
	# This slice ports ONLY getContentType: it does NOT
	# touch UnitType.supportsEnv(int) -- a REAL TWIN of
	# N1631 (Block.supportsEnv), twin-pending and
	# forbidden without separate twin approval -- nor
	# isHidden()/needsBodyOutline() (spares).

	# The value is exactly "ContentType.unit" --
	# the enum constant name, case-sensitive.
	var result: Dictionary = registry_state.source_unit_type_get_content_type_state()
	proof["content_type_is_unit"] = result.get("content_type") == "ContentType.unit"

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
	# slice must return unit, not status (the ordinal
	# neighbour below it).
	proof["content_type_not_status"] = result.get("content_type") != "ContentType.status"

	# TRAP: ContentType.weather is another sibling enum
	# value in the same enum -- the function must
	# not return a neighbouring constant.
	proof["content_type_not_weather"] = result.get("content_type") != "ContentType.weather"

	# The value is a qualified enum name: the
	# "ContentType." prefix plus the bare constant
	# name "unit".
	var text: String = result.get("content_type", "")
	proof["content_type_qualified_name"] = text.begins_with("ContentType.") and text.trim_prefix("ContentType.") == "unit"

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = registry_state.source_unit_type_get_content_type_state()
	proof["content_type_deterministic"] = again == result

	# The value is a bare enum constant name: no
	# spaces, no extra dots, no parentheses.
	var suffix: String = text.trim_prefix("ContentType.")
	proof["content_type_is_enum_constant"] = text.begins_with("ContentType.") and not suffix.contains(" ") and not suffix.contains(".") and not suffix.contains("(")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitTypeGetContentTypeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
