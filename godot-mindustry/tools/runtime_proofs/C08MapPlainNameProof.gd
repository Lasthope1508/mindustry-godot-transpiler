extends Node

const map_state := preload("res://src/game/SourceMapState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Map.plainName() (N2626):
	# Map.plainName() (Map.java:140-142):
	#     public String plainName() {
	#         return Strings.stripColors(name());
	#     }
	# A pure delegate into arc Strings.stripColors
	# (Strings.java:190-213 + parseColorMarkup,
	# frame decided in C8-25 7.1) with the name()
	# value (N2589) precomputed as input. The proof
	# drives the function with synthetic frames
	# (no live game state) and pins every branch
	# of the stripColors spec. TRAP: Colors.get
	# is an exact map lookup, so "[Red]" is NOT a
	# tag; mod-registered color names are out of
	# frame.

	# A named arc-default color tag is stripped.
	proof["plain_name_strips_named_color"] = map_state.source_map_plain_name_state("[red]Frozen Forest").get("plain_name") == "Frozen Forest"

	# A [#hex] tag (6 hex digits) is stripped.
	proof["plain_name_strips_hex"] = map_state.source_map_plain_name_state("[#ff0000]Red Map").get("plain_name") == "Red Map"

	# A [] pop tag is stripped.
	proof["plain_name_strips_pop"] = map_state.source_map_plain_name_state("a[]b").get("plain_name") == "ab"

	# An unknown color name keeps the whole tag literally.
	proof["plain_name_keeps_unknown_name"] = map_state.source_map_plain_name_state("[foo]bar").get("plain_name") == "[foo]bar"

	# A "[" at the end of the string is kept.
	proof["plain_name_keeps_trailing_bracket"] = map_state.source_map_plain_name_state("abc[").get("plain_name") == "abc["

	# "[[" is an escape: one "[" survives and the
	# second "[" is re-examined as a new tag.
	proof["plain_name_escapes_double_bracket"] = map_state.source_map_plain_name_state("[[red]x").get("plain_name") == "[x"

	# The lowercase no-underscore copy of a default
	# name is also a tag.
	proof["plain_name_strips_lowercase_name"] = map_state.source_map_plain_name_state("[lightgray]Grey").get("plain_name") == "Grey"

	# The result carries exactly the one envelope key.
	var one_key_result: Dictionary = map_state.source_map_plain_name_state("[red]Frozen Forest")
	proof["plain_name_returns_one_key_envelope"] = one_key_result.size() == 1 and one_key_result.has("plain_name")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapPlainNameProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
