extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _colors_equal(a: Color, b: Color) -> bool:
	return a.is_equal_approx(b)


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Liquid.barColor() (N2587):
	# Liquid.barColor() (Liquid.java:119-121):
	#     public Color barColor(){
	#         return barColor == null ? color : barColor;
	#     }
	# A pure branch on the presence of the
	# @Nullable barColor field: the bar color when
	# set, else the base color. The frame carries
	# the field's presence (barColor Liquid.java:34,
	# @Nullable) as a bool plus both Colors
	# precomputed (color Liquid.java:30) -- never
	# the live Liquid. The proof drives the function
	# with synthetic frames (no live game state)
	# and pins both branches, comparing Colors
	# channel by channel with tolerance.
	# TRAP (shared name): the Java field `barColor`
	# and the method `barColor()` share a name --
	# the GD side has only the function
	# source_liquid_bar_color_state and the result
	# key "bar_color".
	# TRAP (null, not black): an absent barColor is
	# a missing Color, not Color black -- the frame
	# signals it with bar_color_present, so a black
	# bar color still wins when present.

	# Present red bar, green base: the bar color.
	proof["bar_color_present_red"] = _colors_equal(registry_state.source_liquid_bar_color_state(true, Color(1, 0, 0, 1), Color(0, 1, 0, 1)).get("bar_color"), Color(1, 0, 0, 1))

	# Present blue bar, green base: the bar color.
	proof["bar_color_present_blue"] = _colors_equal(registry_state.source_liquid_bar_color_state(true, Color(0, 0, 1, 1), Color(0, 1, 0, 1)).get("bar_color"), Color(0, 0, 1, 1))

	# Absent bar, green base: the base color -- the
	# red bar passed in is ignored.
	proof["bar_color_absent_green"] = _colors_equal(registry_state.source_liquid_bar_color_state(false, Color(1, 0, 0, 1), Color(0, 1, 0, 1)).get("bar_color"), Color(0, 1, 0, 1))

	# Absent bar, yellow base: the base color.
	proof["bar_color_absent_yellow"] = _colors_equal(registry_state.source_liquid_bar_color_state(false, Color(0, 0, 1, 1), Color(1, 1, 0, 1)).get("bar_color"), Color(1, 1, 0, 1))

	# Present bar equal to the base: either branch
	# gives the same gray.
	proof["bar_color_present_same"] = _colors_equal(registry_state.source_liquid_bar_color_state(true, Color(0.5, 0.5, 0.5, 1), Color(0.5, 0.5, 0.5, 1)).get("bar_color"), Color(0.5, 0.5, 0.5, 1))

	# Present bar with alpha: the alpha survives
	# the present branch.
	proof["bar_color_present_alpha"] = _colors_equal(registry_state.source_liquid_bar_color_state(true, Color(0.2, 0.4, 0.6, 0.25), Color(1, 1, 1, 1)).get("bar_color"), Color(0.2, 0.4, 0.6, 0.25))

	# Absent bar, base with alpha: the alpha
	# survives the absent branch.
	proof["bar_color_absent_alpha"] = _colors_equal(registry_state.source_liquid_bar_color_state(false, Color(1, 0, 0, 1), Color(0.2, 0.4, 0.6, 0.5)).get("bar_color"), Color(0.2, 0.4, 0.6, 0.5))

	# Present black bar, white base: black wins --
	# present is not confused with "empty".
	proof["bar_color_present_black"] = _colors_equal(registry_state.source_liquid_bar_color_state(true, Color(0, 0, 0, 1), Color(1, 1, 1, 1)).get("bar_color"), Color(0, 0, 0, 1))

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LiquidBarColorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
