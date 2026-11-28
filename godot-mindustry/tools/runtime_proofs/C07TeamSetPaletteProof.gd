extends Node

const teams_state := preload("res://src/game/SourceTeamsRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Team.setPalette(Color, Color, Color) (N2497):
	# Team.setPalette (Team.java:148-157):
	#     public void setPalette(Color pal1, Color pal2, Color pal3){
	#         color.set(pal1);
	#         palette[0].set(pal1);
	#         palette[1].set(pal2);
	#         palette[2].set(pal3);
	#         for(int i = 0; i < 3; i++){
	#             palettei[i] = palette[i].rgba();
	#         }
	#         hasPalette = true;
	#     }
	# A mutator, ported as a state transform: the GD
	# function takes the three palette colors as
	# RRGGBBAA hex strings (the N2488 precedent) and
	# returns the whole post-call team color state.
	# palettei is arc Color.rgba8888 of each palette
	# color (arc-core Color.java:211-213), computed
	# here from the hex bytes -- the float32 round-trip
	# is exact for all byte values, so direct byte
	# packing IS the Java result, returned as a signed
	# int32. All expected palettei values below come
	# from an independent Python float32 reference, not
	# from the GD function itself. The proof calls the
	# pure function with synthetic inputs (no live
	# tick, no game state).

	# The sharded stock palette (Team.java:34): the
	# team color is pal1, the palette keeps the three
	# colors in order, palettei holds the exact signed
	# int32 rgba8888 packs, has_palette is true.
	var sharded: Dictionary = teams_state.source_team_set_palette_state("ffd37fff", "eab678ff", "d4816bff")
	proof["set_palette_sharded_values"] = sharded.get("color") == "ffd37fff" and sharded.get("palette") == ["ffd37fff", "eab678ff", "d4816bff"] and sharded.get("palettei") == [-2916353, -357140225, -729715713] and sharded.get("has_palette") == true

	# The crux stock palette (Team.java:35): same shape,
	# different exact packs -- the second palette color
	# is NOT the team color.
	var crux: Dictionary = teams_state.source_team_set_palette_state("f25555ff", "fc8e6cff", "a04553ff")
	proof["set_palette_crux_values"] = crux.get("color") == "f25555ff" and crux.get("palette") == ["f25555ff", "fc8e6cff", "a04553ff"] and crux.get("palettei") == [-229288449, -57774849, -1606069249] and crux.get("has_palette") == true

	# A fully transparent palette: alpha 00 packs to
	# exactly 0, and the hex passes through verbatim --
	# zero is a real color here, not a missing value.
	var transparent: Dictionary = teams_state.source_team_set_palette_state("00000000", "00000000", "00000000")
	proof["set_palette_zero_alpha_passthrough"] = transparent.get("color") == "00000000" and transparent.get("palettei") == [0, 0, 0] and transparent.get("has_palette") == true

	# Black/white extremes: 0x000000ff packs to 255
	# (only the alpha byte set) and 0xffffffff packs to
	# -1 (the signed int32 of all bits set).
	var extremes: Dictionary = teams_state.source_team_set_palette_state("000000ff", "ffffffff", "000000ff")
	proof["set_palette_black_white_extremes"] = extremes.get("palettei") == [255, -1, 255] and extremes.get("color") == "000000ff"

	# TRAP: a 6-char hex defaults alpha to ff, exactly
	# the arc Color.valueOf rule (Color.java:122-131)
	# -- "ffd37f" behaves as "ffd37fff".
	var six_char: Dictionary = teams_state.source_team_set_palette_state("ffd37f", "eab678", "d4816b")
	proof["set_palette_six_char_hex_defaults_alpha_ff"] = six_char.get("color") == "ffd37fff" and six_char.get("palette") == ["ffd37fff", "eab678ff", "d4816bff"] and six_char.get("palettei") == [-2916353, -357140225, -729715713]

	# TRAP: an uppercase #-prefixed hex is normalized
	# to lowercase 8-char RRGGBBAA before packing --
	# "#FFD37F" is the same color as "ffd37fff".
	var normalized: Dictionary = teams_state.source_team_set_palette_state("#FFD37F", "#EAB678", "#D4816B")
	proof["set_palette_uppercase_hash_normalized"] = normalized.get("color") == "ffd37fff" and normalized.get("palettei") == [-2916353, -357140225, -729715713]

	# The team color is ALWAYS pal1, never pal2 or
	# pal3 -- with three distinct inputs the color
	# matches only the first.
	var distinct: Dictionary = teams_state.source_team_set_palette_state("11223344", "55667788", "99aabbcc")
	proof["set_palette_first_color_is_team_color"] = distinct.get("color") == "11223344" and distinct.get("palette") == ["11223344", "55667788", "99aabbcc"] and distinct.get("palettei")[0] == 287454020

	# The result carries exactly the four keys.
	var four_key_result: Dictionary = teams_state.source_team_set_palette_state("ffd37fff", "eab678ff", "d4816bff")
	proof["set_palette_returns_four_keys"] = four_key_result.size() == 4 and four_key_result.has("color") and four_key_result.has("palette") and four_key_result.has("palettei") and four_key_result.has("has_palette")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C07TeamSetPaletteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
