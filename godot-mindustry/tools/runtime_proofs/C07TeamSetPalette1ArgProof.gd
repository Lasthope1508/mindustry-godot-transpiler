extends Node

const teams_state := preload("res://src/game/SourceTeamsRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Team.setPalette(Color) 1-arg (N2502):
	# Team.setPalette (Team.java:143-146):
	#     public void setPalette(Color color){
	#         setPalette(color, color.cpy().mul(0.75f), color.cpy().mul(0.5f));
	#         hasPalette = false;
	#     }
	# A mutator, ported as a state transform: pal2 and
	# pal3 are derived from the input color by arc
	# Color.mul (arc-core Color.java:403-408: r, g, b
	# only, never alpha, then clamp to [0, 1]), the
	# result is the 3-arg delegate (N2497) with
	# has_palette overridden to false AFTER the
	# delegate. The derived bytes are computed in
	# float32 (byte -> byte/255f -> * factor ->
	# (int)(f * 255)) through PackedFloat32Array
	# round-trips. All expected palettei values below
	# come from an independent Python float32
	# reference, not from the GD function itself. The
	# proof calls the pure function with synthetic
	# inputs (no live tick, no game state).

	# The sharded stock palette (Team.java:34): pal1
	# is the team color, pal2 = color mul 0.75f,
	# pal3 = color mul 0.5f, alpha preserved in the
	# derived colors, palettei holds the exact signed
	# int32 rgba8888 packs, has_palette is false.
	var sharded: Dictionary = teams_state.source_team_set_palette_1arg_state("ffd37fff")
	proof["set_palette_1arg_sharded_values"] = sharded.get("color") == "ffd37fff" and sharded.get("palette") == ["ffd37fff", "bf9e5fff", "7f693fff"] and sharded.get("palettei") == [-2916353, -1080139777, 2137604095] and sharded.get("has_palette") == false and sharded.size() == 4

	# The crux stock palette (Team.java:35): same
	# shape, different exact packs -- the second
	# palette color is NOT the team color.
	var crux: Dictionary = teams_state.source_team_set_palette_1arg_state("f25555ff")
	proof["set_palette_1arg_crux_values"] = crux.get("color") == "f25555ff" and crux.get("palette") == ["f25555ff", "b53f3fff", "792a2aff"] and crux.get("palettei") == [-229288449, -1254146049, 2032806655] and crux.get("has_palette") == false

	# TRAP: the 3-arg delegate sets hasPalette = true
	# (Team.java:156) -- the 1-arg form overrides it
	# to false AFTER the delegate (Team.java:145).
	# With the same three colors, the delegate's
	# result and the 1-arg result agree on color,
	# palette and palettei, and differ ONLY on
	# has_palette.
	var delegated: Dictionary = teams_state.source_team_set_palette_state("ffd37fff", "bf9e5fff", "7f693fff")
	proof["set_palette_1arg_has_palette_false_after_delegate"] = delegated.get("has_palette") == true and delegated.get("color") == sharded.get("color") and delegated.get("palette") == sharded.get("palette") and delegated.get("palettei") == sharded.get("palettei") and sharded.get("has_palette") == false

	# TRAP: arc Color.mul never touches alpha -- pal2
	# and pal3 keep the input alpha (0x80) while
	# their RGB is scaled.
	var alpha: Dictionary = teams_state.source_team_set_palette_1arg_state("11223380")
	proof["set_palette_1arg_alpha_preserved_in_derived"] = alpha.get("palette") == ["11223380", "0c192680", "08111980"] and alpha.get("palettei") == [287454080, 202974848, 135338368] and alpha.get("has_palette") == false

	# A fully transparent palette: alpha 00 stays 00
	# in the derived colors, and every pack is exactly
	# 0 -- zero is a real color here, not a missing
	# value.
	var transparent: Dictionary = teams_state.source_team_set_palette_1arg_state("00000000")
	proof["set_palette_1arg_zero_alpha_passthrough"] = transparent.get("color") == "00000000" and transparent.get("palette") == ["00000000", "00000000", "00000000"] and transparent.get("palettei") == [0, 0, 0] and transparent.get("has_palette") == false

	# Black/white extremes: black stays black
	# (0x000000ff packs to 255) and white derives
	# bfbfbfff / 7f7f7fff (0xffffffff packs to -1).
	var black: Dictionary = teams_state.source_team_set_palette_1arg_state("000000ff")
	var white: Dictionary = teams_state.source_team_set_palette_1arg_state("ffffffff")
	proof["set_palette_1arg_black_white_extremes"] = black.get("palette") == ["000000ff", "000000ff", "000000ff"] and black.get("palettei") == [255, 255, 255] and white.get("palette") == ["ffffffff", "bfbfbfff", "7f7f7fff"] and white.get("palettei") == [-1, -1077952513, 2139062271]

	# TRAP: a 6-char hex defaults alpha to ff, exactly
	# the arc Color.valueOf rule (Color.java:122-131)
	# -- "ffd37f" behaves as "ffd37fff".
	var six_char: Dictionary = teams_state.source_team_set_palette_1arg_state("ffd37f")
	proof["set_palette_1arg_six_char_hex_defaults_alpha_ff"] = six_char.get("color") == "ffd37fff" and six_char.get("palette") == ["ffd37fff", "bf9e5fff", "7f693fff"] and six_char.get("palettei") == [-2916353, -1080139777, 2137604095]

	# TRAP: an uppercase #-prefixed hex is normalized
	# to lowercase 8-char RRGGBBAA before deriving --
	# "#FFD37F" is the same color as "ffd37fff".
	var normalized: Dictionary = teams_state.source_team_set_palette_1arg_state("#FFD37F")
	proof["set_palette_1arg_uppercase_hash_normalized"] = normalized.get("color") == "ffd37fff" and normalized.get("palette") == ["ffd37fff", "bf9e5fff", "7f693fff"] and normalized.get("palettei") == [-2916353, -1080139777, 2137604095]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C07TeamSetPalette1ArgProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
