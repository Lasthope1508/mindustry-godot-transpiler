extends Node

const wave_spawner_state := preload("res://src/game/SourceWaveSpawnerState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- WaveSpawner.reset() (N2499):
	# WaveSpawner.reset() (WaveSpawner.java:217-227): the 6
	# distinct body exprs only -- `spawning = false;` (:218),
	# `spawns.clear();` (:219), `for(Tile tile : world.tiles){`
	# (:221), `if(tile.overlay() == Blocks.spawn){` (:222) and
	# `spawns.add(tile);` (:223). TRAP: `spawning = false;` is
	# UNCONDITIONAL -- unlike isSpawning() (:213-215), which ANDs
	# `!net.client()`; no client condition is folded into reset.
	# `spawns.clear();` then re-add means NO old spawn tile
	# survives: the output is built from world.tiles alone.
	# `tile.overlay() == Blocks.spawn` compares by overlay
	# identity; Blocks.spawn is `new SpawnBlock("spawn")`
	# (Blocks.java:193), so GD compares the tile dict's
	# "overlay" name to "spawn". The proof calls the pure
	# function with synthetic tile lists (no live tick, no
	# spawner, no world scan).

	var spawn_a := {"x": 1, "y": 2, "overlay": "spawn"}
	var spawn_b := {"x": 5, "y": 6, "overlay": "spawn"}
	var stone := {"x": 3, "y": 4, "overlay": "stone"}
	var air := {"x": 7, "y": 8, "overlay": "air"}
	var no_overlay := {"x": 9, "y": 10, "overlay": null}
	var no_overlay_key := {"x": 11, "y": 12}

	# Empty world -> empty spawns, spawning false.
	var empty_result: Dictionary = wave_spawner_state.source_wave_spawner_reset_state([])
	proof["empty_world_returns_empty_spawns"] = empty_result.get("spawns") == [] and empty_result.get("spawning") == false

	# Tiles with other overlays (or none) are ignored.
	var ignored_result: Dictionary = wave_spawner_state.source_wave_spawner_reset_state([stone, air, no_overlay, no_overlay_key])
	proof["non_spawn_tiles_ignored"] = ignored_result.get("spawns") == [] and ignored_result.get("spawning") == false

	# Spawn tiles are kept, in world.tiles scan order, and
	# only spawn tiles -- the stone/air tiles between them
	# do not appear and do not shift the order.
	var mixed_result: Dictionary = wave_spawner_state.source_wave_spawner_reset_state([stone, spawn_a, air, spawn_b])
	proof["spawn_tiles_collected_in_order"] = mixed_result.get("spawns") == [spawn_a, spawn_b]

	# spawning is false UNCONDITIONALLY: reset takes no
	# is_client input at all, unlike isSpawning() which ANDs
	# !net.client() -- there is no input that could make it
	# true.
	proof["spawning_always_false"] = wave_spawner_state.source_wave_spawner_reset_state([spawn_a]).get("spawning") == false

	# Exactly 2 result keys: spawning, spawns.
	proof["reset_returns_two_keys"] = wave_spawner_state.source_wave_spawner_reset_state([spawn_a]).size() == 2

	# All-spawn world -> every tile, same order, same dicts.
	var all_result: Dictionary = wave_spawner_state.source_wave_spawner_reset_state([spawn_a, spawn_b])
	proof["all_spawn_world_returns_all"] = all_result.get("spawns") == [spawn_a, spawn_b]

	# A null overlay (or a missing "overlay" key) is not
	# Blocks.spawn and is never collected.
	var null_result: Dictionary = wave_spawner_state.source_wave_spawner_reset_state([no_overlay, no_overlay_key, spawn_a])
	proof["null_overlay_ignored"] = null_result.get("spawns") == [spawn_a]

	# A second call on the same inputs yields the same value:
	# reset is a pure function of world.tiles, with no hidden
	# state (no old spawns are kept between calls -- clear()
	# discards them, and the function takes no old-spawns
	# input at all).
	var second: Dictionary = wave_spawner_state.source_wave_spawner_reset_state([stone, spawn_a, air, spawn_b])
	proof["reset_idempotent_second_call"] = second.get("spawns") == [spawn_a, spawn_b] and second.get("spawning") == false and second.size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C07WaveSpawnerResetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
