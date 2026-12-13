extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- OreFilter.apply(GenerateInput) (N2748, maps/filters/OreFilter.java)
	var above: Dictionary = state.source_ore_filter_apply_state("air", "stone", "air", true, 0.9, 0.81, "ore-copper", "air")
	proof["ore_above_threshold_sets"] = above.get("overlay") == "ore-copper"
	var equal: Dictionary = state.source_ore_filter_apply_state("air", "stone", "air", true, 0.81, 0.81, "ore-copper", "air")
	proof["ore_equal_threshold_keeps"] = equal.get("overlay") == "air"
	var spawn: Dictionary = state.source_ore_filter_apply_state("air", "stone", "spawn", true, 0.99, 0.81, "ore-copper", "air")
	proof["ore_spawn_overlay_keeps"] = spawn.get("overlay") == "spawn"
	proof["ore_target_air_sets"] = above.get("overlay") == "ore-copper" and above.get("floor") == "stone"
	var floor_match: Dictionary = state.source_ore_filter_apply_state("air", "sand", "air", true, 0.9, 0.81, "ore-lead", "sand")
	var overlay_match: Dictionary = state.source_ore_filter_apply_state("air", "stone", "pebbles", true, 0.9, 0.81, "ore-lead", "pebbles")
	proof["ore_target_match_sets"] = floor_match.get("overlay") == "ore-lead" and overlay_match.get("overlay") == "ore-lead"
	var mismatch: Dictionary = state.source_ore_filter_apply_state("air", "stone", "air", true, 0.9, 0.81, "ore-lead", "sand")
	proof["ore_target_mismatch_keeps"] = mismatch.get("overlay") == "air"
	var no_surface: Dictionary = state.source_ore_filter_apply_state("stone-wall", "deep-water", "air", false, 0.99, 0.81, "ore-copper", "air")
	proof["ore_no_surface_keeps"] = no_surface.get("overlay") == "air"
	proof["ore_passthrough"] = no_surface.get("block") == "stone-wall" and no_surface.get("floor") == "deep-water" and above.keys() == ["block", "floor", "overlay"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08OreFilterApplyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
