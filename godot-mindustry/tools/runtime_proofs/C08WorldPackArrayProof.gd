extends Node

const world_state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.packArray(int, int) (N2557):
	# World.packArray(int, int) (World.java:178-180):
	#     public int packArray(int x, int y){
	#         return x + y * tiles.width;
	#     }
	# A single pure row-major index: the flat index
	# of tile (x, y) in a map whose width is
	# tiles.width. tiles.width is the Tiles field
	# (Tiles.java:13, `public final int width,
	# height;`, reached via the World.tiles field
	# at World.java:33), passed in as a
	# precomputed int input, not hard-coded. The
	# proof drives the function with synthetic
	# frames (no live game state) and pins every
	# branch. TRAP (expression order): Java
	# evaluates `y * tiles.width` before adding
	# `x` -- the proof pins a case that separates
	# `x + y * width` from `(x + y) * width` and
	# from `x * y + width`. TRAP (int32 overflow):
	# Java int arithmetic wraps on overflow while
	# GDScript int is 64-bit -- the function adds
	# NO wrap emulation, and the proof pins only
	# values inside the int32 range, including the
	# boundary. TRAP (no clamp): a negative x or
	# y computes straight through -- Java does no
	# bounds or null check. TRAP (conv/toTile are
	# not this slice): World.conv(float)
	# (World.java:165-167) is a twin of
	# N638/N1078/N2284/N2293 and World.toTile
	# (World.java:174-176) is a twin of
	# N918/N1401-N1404 -- only the row-major
	# index is ported here.

	# The origin indexes to zero.
	proof["pack_array_origin_returns_zero"] = (
		world_state.source_world_pack_array_state(0, 0, 10)["index"] == 0
		and world_state.source_world_pack_array_state(0, 0, 1)["index"] == 0
		and world_state.source_world_pack_array_state(0, 0, 100)["index"] == 0
	)

	# In the first row (y = 0) the index is just x.
	proof["pack_array_first_row_is_x"] = (
		world_state.source_world_pack_array_state(3, 0, 10)["index"] == 3
		and world_state.source_world_pack_array_state(9, 0, 7)["index"] == 9
		and world_state.source_world_pack_array_state(0, 0, 10)["index"] == 0
	)

	# Row-major order: each row adds one full width.
	proof["pack_array_row_major_order"] = (
		world_state.source_world_pack_array_state(0, 1, 10)["index"] == 10
		and world_state.source_world_pack_array_state(1, 1, 10)["index"] == 11
		and world_state.source_world_pack_array_state(5, 2, 10)["index"] == 25
		and world_state.source_world_pack_array_state(9, 3, 10)["index"] == 39
	)

	# The multiply happens before the add: (2, 3,
	# 10) is 2 + 3 * 10 = 32, not (2 + 3) * 10 =
	# 50 and not 2 * 3 + 10 = 16.
	proof["pack_array_multiply_before_add"] = (
		world_state.source_world_pack_array_state(2, 3, 10)["index"] == 32
		and world_state.source_world_pack_array_state(4, 5, 7)["index"] == 39
		and world_state.source_world_pack_array_state(1, 2, 3)["index"] == 7
	)

	# Negative coords compute straight through --
	# no clamp, no bounds check.
	proof["pack_array_negative_coords_unclamped"] = (
		world_state.source_world_pack_array_state(-1, -1, 10)["index"] == -11
		and world_state.source_world_pack_array_state(-5, 2, 10)["index"] == 15
		and world_state.source_world_pack_array_state(0, -1, 10)["index"] == -10
		and world_state.source_world_pack_array_state(-10, 0, 10)["index"] == -10
	)

	# tiles_width is a precomputed input, not a
	# hard-coded width: the same (x, y) indexes
	# differently at different widths.
	proof["pack_array_width_input_scales"] = (
		world_state.source_world_pack_array_state(2, 3, 5)["index"] == 17
		and world_state.source_world_pack_array_state(2, 3, 10)["index"] == 32
		and world_state.source_world_pack_array_state(1, 1, 7)["index"] == 8
		and world_state.source_world_pack_array_state(1, 1, 100)["index"] == 101
	)

	# Values inside the int32 range, including the
	# boundary: (0, 214748364, 10) -> 2147483640
	# and (2147483647, 0, 10) -> 2147483647, both
	# still inside int32. No value past the int32
	# range is pinned -- the Java wrap behavior is
	# not invented.
	proof["pack_array_int32_boundary"] = (
		world_state.source_world_pack_array_state(0, 214748364, 10)["index"] == 2147483640
		and world_state.source_world_pack_array_state(2147483647, 0, 10)["index"] == 2147483647
		and world_state.source_world_pack_array_state(2147483647, 0, 1)["index"] == 2147483647
		and world_state.source_world_pack_array_state(7, 214748364, 10)["index"] == 2147483647
	)

	# The result is the one-key envelope
	# {"index": ...} with an int value.
	var envelope: Dictionary = world_state.source_world_pack_array_state(2, 3, 10)
	var zero_envelope: Dictionary = world_state.source_world_pack_array_state(0, 0, 10)
	proof["pack_array_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("index")
		and envelope["index"] is int
		and envelope["index"] == 32
		and zero_envelope.size() == 1
		and zero_envelope.has("index")
		and zero_envelope["index"] is int
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldPackArrayProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
