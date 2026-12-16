extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var px: Array = [0xFF0000FF, 0, 255, 0x00FF0080, 0x0000FF7F]
	var r0: Dictionary = state.source_content_loader_load_colors_state(5, px, 5)
	proof["lc_assigns_rgba"] = r0.get("colors")[0].get("index") == 0 and r0.get("colors")[0].get("map_color") == [1.0, 0.0, 0.0, 1.0] and r0.get("colors")[0].get("has_color") == true
	proof["lc_skip_zero_and_255"] = r0.get("skipped") == [1, 2] and r0.get("colors").size() == 3
	proof["lc_square_alpha_strict"] = r0.get("colors")[1].get("square_sprite") == true and r0.get("colors")[2].get("square_sprite") == false
	proof["lc_alpha_forced_one"] = r0.get("colors")[1].get("map_color")[3] == 1.0 and r0.get("colors")[1].get("map_color")[1] == 1.0
	var r1: Dictionary = state.source_content_loader_load_colors_state(5, px, 2)
	proof["lc_beyond_blocks_skipped"] = r1.get("colors").size() == 1 and r1.get("skipped") == [1]
	proof["lc_dispose_and_mapper_ops"] = r0.get("ops") == [["pixmap_new", "sprites/block_colors.png"], ["pixmap_dispose"], ["color_mapper_load"]]
	var r2: Dictionary = state.source_content_loader_load_colors_state(1, [-16776961], 1)
	proof["lc_negative_color_bits"] = r2.get("colors")[0].get("map_color") == [1.0, 0.0, 0.0, 1.0]
	var r3: Dictionary = state.source_content_loader_load_colors_state(3, [0xFF0000FF], 3)
	proof["lc_short_pixels_zero"] = r3.get("colors").size() == 1 and r3.get("skipped") == [1, 2]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderLoadColorsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
