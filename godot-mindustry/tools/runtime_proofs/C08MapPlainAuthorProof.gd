extends Node

const map_state := preload("res://src/game/SourceMapState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Map.plainAuthor() (N2626):
	# Map.plainAuthor() (Map.java:144-146):
	#     public String plainAuthor(){
	#         return Strings.stripColors(author());
	#     }
	# A pure delegate into arc Strings.stripColors
	# (Strings.java:190-213 + parseColorMarkup,
	# frame decided in C8-25 7.1) with the author()
	# value (N2589) precomputed as input. The proof
	# drives the function with synthetic frames
	# (no live game state) and pins every branch
	# of the stripColors spec. TRAP: Colors.get
	# is an exact map lookup, so "[Red]" is NOT a
	# tag; mod-registered color names are out of
	# frame.

	# A named arc-default color tag is stripped.
	proof["plain_author_strips_named_color"] = map_state.source_map_plain_author_state("[scarlet]Anuke").get("plain_author") == "Anuke"

	# A [#hex] tag (6 hex digits) is stripped.
	proof["plain_author_strips_hex"] = map_state.source_map_plain_author_state("[#00ff00]Bob").get("plain_author") == "Bob"

	# A [] pop tag is stripped.
	proof["plain_author_strips_pop"] = map_state.source_map_plain_author_state("Jo[]hn").get("plain_author") == "John"

	# An unknown color name keeps the whole tag literally.
	proof["plain_author_keeps_unknown_name"] = map_state.source_map_plain_author_state("[bar]Ann").get("plain_author") == "[bar]Ann"

	# A "[" at the end of the string is kept.
	proof["plain_author_keeps_trailing_bracket"] = map_state.source_map_plain_author_state("Sam[").get("plain_author") == "Sam["

	# "[[" is an escape: one "[" survives and the
	# second "[" is re-examined as a new tag.
	proof["plain_author_escapes_double_bracket"] = map_state.source_map_plain_author_state("[[white]Al").get("plain_author") == "[Al"

	# The lowercase no-underscore copy of a default
	# name is also a tag.
	proof["plain_author_strips_lowercase_name"] = map_state.source_map_plain_author_state("[darkgrey]Max").get("plain_author") == "Max"

	# The result carries exactly the one envelope key.
	var one_key_result: Dictionary = map_state.source_map_plain_author_state("[scarlet]Anuke")
	proof["plain_author_returns_one_key_envelope"] = one_key_result.size() == 1 and one_key_result.has("plain_author")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapPlainAuthorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
