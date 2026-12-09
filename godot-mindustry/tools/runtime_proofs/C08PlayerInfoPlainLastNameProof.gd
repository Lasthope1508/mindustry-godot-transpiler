extends Node

const administration_state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- PlayerInfo.plainLastName() (N2626):
	# PlayerInfo.plainLastName()
	# (Administration.java:640-642, inner class
	# PlayerInfo):
	#         public String plainLastName(){
	#             return Strings.stripColors(lastName);
	#         }
	# A pure delegate into arc Strings.stripColors
	# (Strings.java:190-213 + parseColorMarkup,
	# frame decided in C8-25 7.1) with the lastName
	# field precomputed as input. The proof drives
	# the function with synthetic frames (no live
	# game state) and pins every branch of the
	# stripColors spec. TRAP: Colors.get is an
	# exact map lookup, so "[Red]" is NOT a tag;
	# mod-registered color names are out of frame.

	# A named arc-default color tag is stripped.
	proof["plain_last_name_strips_named_color"] = administration_state.source_player_info_plain_last_name_state("[red]PlayerOne").get("plain_last_name") == "PlayerOne"

	# A [#hex] tag with 8 hex digits is stripped.
	proof["plain_last_name_strips_hex"] = administration_state.source_player_info_plain_last_name_state("[#ff000080]Ghost").get("plain_last_name") == "Ghost"

	# A [] pop tag is stripped.
	proof["plain_last_name_strips_pop"] = administration_state.source_player_info_plain_last_name_state("A[]B").get("plain_last_name") == "AB"

	# An unknown color name keeps the whole tag literally.
	proof["plain_last_name_keeps_unknown_name"] = administration_state.source_player_info_plain_last_name_state("[xyz]Bob").get("plain_last_name") == "[xyz]Bob"

	# A "[" at the end of the string is kept.
	proof["plain_last_name_keeps_trailing_bracket"] = administration_state.source_player_info_plain_last_name_state("Name[").get("plain_last_name") == "Name["

	# "[[" is an escape: one "[" survives and the
	# second "[" is re-examined as a new tag.
	proof["plain_last_name_escapes_double_bracket"] = administration_state.source_player_info_plain_last_name_state("[[scarlet]S").get("plain_last_name") == "[S"

	# The lowercase no-underscore copy of a default
	# name is also a tag.
	proof["plain_last_name_strips_lowercase_name"] = administration_state.source_player_info_plain_last_name_state("[lightgray]Grey").get("plain_last_name") == "Grey"

	# The result carries exactly the one envelope key.
	var one_key_result: Dictionary = administration_state.source_player_info_plain_last_name_state("[red]PlayerOne")
	proof["plain_last_name_returns_one_key_envelope"] = one_key_result.size() == 1 and one_key_result.has("plain_last_name")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlayerInfoPlainLastNameProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
