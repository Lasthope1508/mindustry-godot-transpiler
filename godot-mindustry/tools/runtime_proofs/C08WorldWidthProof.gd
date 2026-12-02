extends Node

const world_state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.width() (N2565):
	# World.width() (World.java:90-92):
	#     public int width(){
	#         return tiles.width;
	#     }
	# A single pure accessor: the map width in
	# tiles, not pixels. tiles.width is the
	# Tiles field (Tiles.java:13, `public final
	# int width, height;`, reached via the
	# World.tiles field at World.java:33),
	# passed in as a precomputed int input, not
	# hard-coded. The proof drives the function
	# with synthetic frames (no live game state)
	# and pins every branch.
	# TRAP (tile count, not pixels): the return
	# is the number of tiles horizontally, NOT
	# width() * tilesize -- that product is
	# unitWidth(), a separate later slice that
	# delegates into width(); 100 tiles at
	# tilesize 8 would be 800 pixels, and the
	# function must return 100, not 800.
	# TRAP (no clamp): Java does no null or
	# bounds check -- a negative tiles_width
	# passes straight through. TRAP (int32
	# range): Java int is 32-bit while GDScript
	# int is 64-bit -- the function adds NO wrap
	# emulation, and the proof pins only values
	# inside the int32 range. TRAP (conv/toTile
	# are not this slice): World.conv(float)
	# (World.java:165-167) is a twin of
	# N638/N1078/N2284/N2293 and World.toTile
	# (World.java:174-176) is a twin of
	# N918/N1401-N1404 -- only width is ported
	# here; World.height() (World.java:94-96)
	# is the pair of this method and is a
	# separate later slice.

	# A zero-width map returns zero -- the
	# accessor returns its input unchanged.
	proof["width_zero_returns_zero"] = (
		world_state.source_world_width_state(0)["width"] == 0
	)

	# Small maps return their tile count
	# unchanged.
	proof["width_small_map_returns_tiles"] = (
		world_state.source_world_width_state(10)["width"] == 10
		and world_state.source_world_width_state(64)["width"] == 64
		and world_state.source_world_width_state(128)["width"] == 128
	)

	# Large maps return their tile count
	# unchanged.
	proof["width_large_map_returns_tiles"] = (
		world_state.source_world_width_state(500)["width"] == 500
		and world_state.source_world_width_state(512)["width"] == 512
		and world_state.source_world_width_state(1000)["width"] == 1000
	)

	# The return is a tile count, not pixels:
	# 100 tiles at tilesize 8 would be 800
	# pixels, and the function returns 100,
	# not 800; 256 tiles would be 2048 pixels,
	# and the function returns 256, not 2048.
	proof["width_is_tile_count_not_pixels"] = (
		world_state.source_world_width_state(100)["width"] == 100
		and world_state.source_world_width_state(100)["width"] != 800
		and world_state.source_world_width_state(256)["width"] == 256
		and world_state.source_world_width_state(256)["width"] != 2048
	)

	# tiles_width is a precomputed input, not a
	# hard-coded width: different widths return
	# different values.
	proof["width_different_inputs_differ"] = (
		world_state.source_world_width_state(64)["width"] == 64
		and world_state.source_world_width_state(128)["width"] == 128
		and world_state.source_world_width_state(256)["width"] == 256
		and world_state.source_world_width_state(64)["width"] != world_state.source_world_width_state(128)["width"]
		and world_state.source_world_width_state(128)["width"] != world_state.source_world_width_state(256)["width"]
	)

	# No clamp: a negative tiles_width computes
	# straight through -- Java does no bounds
	# or null check.
	proof["width_negative_unclamped"] = (
		world_state.source_world_width_state(-1)["width"] == -1
		and world_state.source_world_width_state(-5)["width"] == -5
	)

	# Values inside the int32 range, including
	# the boundary, pass through unchanged.
	proof["width_int32_boundary"] = (
		world_state.source_world_width_state(2147483647)["width"] == 2147483647
		and world_state.source_world_width_state(2147483646)["width"] == 2147483646
	)

	# The result is the one-key envelope
	# {"width": ...} with an int value.
	var envelope: Dictionary = world_state.source_world_width_state(128)
	var zero_envelope: Dictionary = world_state.source_world_width_state(0)
	proof["width_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("width")
		and envelope["width"] is int
		and envelope["width"] == 128
		and zero_envelope.size() == 1
		and zero_envelope.has("width")
		and zero_envelope["width"] is int
		and zero_envelope["width"] == 0
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldWidthProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
