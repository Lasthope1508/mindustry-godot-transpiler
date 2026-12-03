extends Node

const world_state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.unitWidth() (N2574):
	# World.unitWidth() (World.java:98-100):
	#     public int unitWidth(){
	#         return width()*tilesize;
	#     }
	# A pure delegate into width() (N2565): the
	# map width in pixels, not tiles. width()
	# returns the tile count (Tiles.width,
	# Tiles.java:13, reached via the World.tiles
	# field at World.java:33) and tilesize is
	# the Vars constant (Vars.java:135, `public
	# static final int tilesize = 8`, via
	# `import static mindustry.Vars.*` in
	# World.java:28); both are passed in as
	# precomputed int inputs, not hard-coded.
	# The proof drives the function with
	# synthetic frames (no live game state) and
	# pins every branch.
	# TRAP (pixel width, not tile count): the
	# return is width() * tilesize -- 100 tiles
	# at tilesize 8 is 800 pixels, not 100.
	# TRAP (tilesize not hard-coded): the proof
	# pins tilesize 16 and 4 to prove the
	# function does not hard-code 8. TRAP (no
	# clamp): Java multiplies straight through
	# -- a negative tiles_width passes through.
	# TRAP (int32 range): Java int is 32-bit
	# while GDScript int is 64-bit -- the
	# function adds NO wrap emulation, and the
	# proof pins only products inside the int32
	# range. TRAP (conv/toTile are not this
	# slice): World.conv(float)
	# (World.java:165-167) is a twin of
	# N638/N1078/N2284/N2293 and World.toTile
	# (World.java:174-176) is a twin of
	# N918/N1401-N1404 -- only unitWidth is
	# ported here; World.unitHeight()
	# (World.java:102-104) is the pair of this
	# method and delegates into height(), a
	# separate later slice.

	# A zero-width map returns zero -- the
	# delegate returns width() * tilesize, and
	# 0 * tilesize is 0 for any tilesize.
	proof["unit_width_zero_returns_zero"] = (
		world_state.source_world_unit_width_state(0, 8)["unit_width"] == 0
		and world_state.source_world_unit_width_state(0, 16)["unit_width"] == 0
	)

	# Small maps return their pixel width:
	# tiles * tilesize.
	proof["unit_width_small_map_returns_pixels"] = (
		world_state.source_world_unit_width_state(10, 8)["unit_width"] == 80
		and world_state.source_world_unit_width_state(64, 8)["unit_width"] == 512
		and world_state.source_world_unit_width_state(128, 8)["unit_width"] == 1024
	)

	# The return is a pixel width, not a tile
	# count: 100 tiles at tilesize 8 is 800
	# pixels, not 100; 256 tiles is 2048
	# pixels, not 256.
	proof["unit_width_is_pixels_not_tiles"] = (
		world_state.source_world_unit_width_state(100, 8)["unit_width"] == 800
		and world_state.source_world_unit_width_state(100, 8)["unit_width"] != 100
		and world_state.source_world_unit_width_state(256, 8)["unit_width"] == 2048
		and world_state.source_world_unit_width_state(256, 8)["unit_width"] != 256
	)

	# tilesize is a precomputed input, not a
	# hard-coded 8: the same tile count with
	# tilesize 16 is twice the tilesize-8
	# value, and with tilesize 4 it is half.
	proof["unit_width_tilesize_not_hardcoded"] = (
		world_state.source_world_unit_width_state(100, 16)["unit_width"] == 1600
		and world_state.source_world_unit_width_state(100, 4)["unit_width"] == 400
		and world_state.source_world_unit_width_state(100, 8)["unit_width"] == 800
		and world_state.source_world_unit_width_state(100, 16)["unit_width"] != world_state.source_world_unit_width_state(100, 8)["unit_width"]
		and world_state.source_world_unit_width_state(100, 4)["unit_width"] != world_state.source_world_unit_width_state(100, 8)["unit_width"]
	)

	# tiles_width is a precomputed input, not a
	# hard-coded width: different widths return
	# different pixel widths.
	proof["unit_width_different_inputs_differ"] = (
		world_state.source_world_unit_width_state(64, 8)["unit_width"] == 512
		and world_state.source_world_unit_width_state(128, 8)["unit_width"] == 1024
		and world_state.source_world_unit_width_state(256, 8)["unit_width"] == 2048
		and world_state.source_world_unit_width_state(64, 8)["unit_width"] != world_state.source_world_unit_width_state(128, 8)["unit_width"]
		and world_state.source_world_unit_width_state(128, 8)["unit_width"] != world_state.source_world_unit_width_state(256, 8)["unit_width"]
	)

	# No clamp: a negative tiles_width computes
	# straight through -- Java does no bounds
	# or null check.
	proof["unit_width_negative_unclamped"] = (
		world_state.source_world_unit_width_state(-1, 8)["unit_width"] == -8
		and world_state.source_world_unit_width_state(-5, 8)["unit_width"] == -40
	)

	# Products inside the int32 range, including
	# the boundary at tilesize 1, pass through
	# unchanged. Products past the int32 range
	# are NOT pinned (no wrap emulation).
	proof["unit_width_int32_boundary"] = (
		world_state.source_world_unit_width_state(2147483647, 1)["unit_width"] == 2147483647
		and world_state.source_world_unit_width_state(2147483646, 1)["unit_width"] == 2147483646
	)

	# The result is the one-key envelope
	# {"unit_width": ...} with an int value.
	var envelope: Dictionary = world_state.source_world_unit_width_state(128, 8)
	var zero_envelope: Dictionary = world_state.source_world_unit_width_state(0, 8)
	proof["unit_width_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("unit_width")
		and envelope["unit_width"] is int
		and envelope["unit_width"] == 1024
		and zero_envelope.size() == 1
		and zero_envelope.has("unit_width")
		and zero_envelope["unit_width"] is int
		and zero_envelope["unit_width"] == 0
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldUnitWidthProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
