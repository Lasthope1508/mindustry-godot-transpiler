extends Node

const map_state := preload("res://src/game/SourceMapState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Map.plainDescription() (N2626):
	# Map.plainDescription() (Map.java:148-150):
	#     public String plainDescription(){
	#         return Strings.stripColors(description());
	#     }
	# A pure delegate into arc Strings.stripColors
	# (Strings.java:190-213 + parseColorMarkup,
	# frame decided in C8-25 7.1) with the
	# description() value (N2589) precomputed as
	# input. The proof drives the function with
	# synthetic frames (no live game state) and
	# pins every branch of the stripColors spec.
	# TRAP: Colors.get is an exact map lookup, so
	# "[Red]" is NOT a tag; mod-registered color
	# names are out of frame.

	# A named arc-default color tag is stripped.
	proof["plain_description_strips_named_color"] = map_state.source_map_plain_description_state("[white]A cold map").get("plain_description") == "A cold map"

	# A [#hex] tag with 1 hex digit is stripped.
	proof["plain_description_strips_hex"] = map_state.source_map_plain_description_state("[#f00]Short").get("plain_description") == "Short"

	# [] pop tags are stripped.
	proof["plain_description_strips_pop"] = map_state.source_map_plain_description_state("x[]y[]z").get("plain_description") == "xyz"

	# An unknown color name keeps the whole tag literally.
	proof["plain_description_keeps_unknown_name"] = map_state.source_map_plain_description_state("[nope]text").get("plain_description") == "[nope]text"

	# A "[" at the end of the string is kept.
	proof["plain_description_keeps_trailing_bracket"] = map_state.source_map_plain_description_state("end[").get("plain_description") == "end["

	# "[[" is an escape: one "[" survives and the
	# second "[" is re-examined as a new tag.
	proof["plain_description_escapes_double_bracket"] = map_state.source_map_plain_description_state("[[red]d").get("plain_description") == "[d"

	# The lowercase no-underscore copy of a default
	# name is also a tag.
	proof["plain_description_strips_lowercase_name"] = map_state.source_map_plain_description_state("[goldenrod]Gold").get("plain_description") == "Gold"

	# The result carries exactly the one envelope key.
	var one_key_result: Dictionary = map_state.source_map_plain_description_state("[white]A cold map")
	proof["plain_description_returns_one_key_envelope"] = one_key_result.size() == 1 and one_key_result.has("plain_description")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapPlainDescriptionProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
