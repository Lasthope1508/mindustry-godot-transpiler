extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TerrainFilter.apply(GenerateInput) (N2748, maps/filters/TerrainFilter.java)
	var floor_set: Dictionary = state.source_terrain_filter_apply_state("air", "dirt", "pebbles", 0.0, 5, 5, 10, 10, 2.1, 0.9, "stone", "stone-wall")
	proof["terrain_floor_always_set"] = floor_set.get("floor") == "stone" and floor_set.get("block") == "air"
	var floor_air: Dictionary = state.source_terrain_filter_apply_state("air", "dirt", "air", 0.0, 5, 5, 10, 10, 2.1, 0.9, "air", "stone-wall")
	proof["terrain_floor_air_keeps"] = floor_air.get("floor") == "dirt"
	var at: Dictionary = state.source_terrain_filter_apply_state("air", "dirt", "air", 0.5, 5, 5, 10, 10, 2.1, 0.5, "stone", "stone-wall")
	proof["terrain_block_at_threshold"] = at.get("block") == "stone-wall"
	var below: Dictionary = state.source_terrain_filter_apply_state("air", "dirt", "air", 0.49, 5, 5, 10, 10, 2.1, 0.5, "stone", "stone-wall")
	proof["terrain_block_below_keeps"] = below.get("block") == "air"
	var corner: Dictionary = state.source_terrain_filter_apply_state("air", "dirt", "air", 0.0, 0, 0, 10, 10, 2.0, 1.4, "stone", "stone-wall")
	proof["terrain_circle_term_pushes_over"] = corner.get("block") == "stone-wall"
	var center: Dictionary = state.source_terrain_filter_apply_state("air", "dirt", "air", 0.0, 5, 5, 10, 10, 2.0, 0.1, "stone", "stone-wall")
	proof["terrain_center_no_boost"] = center.get("block") == "air"
	proof["terrain_overlay_passthrough"] = floor_set.get("overlay") == "pebbles"
	proof["terrain_result_keys"] = floor_set.keys() == ["block", "floor", "overlay"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TerrainFilterApplyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
