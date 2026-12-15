extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- RiverNoiseFilter.apply(GenerateInput) (N2785)
	var all: Dictionary = state.source_river_noise_filter_apply_state("dirt-wall", "dirt", "pebbles", true, 0.9, 0.0, 0.1, "air", "water", "deepwater", "sand-wall")
	proof["river_sets_floor_block_floor2"] = all.get("floor") == "deepwater" and all.get("block") == "sand-wall" and all.get("overlay") == "pebbles"
	var equal: Dictionary = state.source_river_noise_filter_apply_state("dirt-wall", "dirt", "air", true, 0.0, 0.0, 0.1, "air", "water", "deepwater", "sand-wall")
	proof["river_equal_threshold_applies"] = equal.get("floor") == "water" and equal.get("block") == "sand-wall"
	var below: Dictionary = state.source_river_noise_filter_apply_state("dirt-wall", "dirt", "air", true, -0.1, 0.0, 0.1, "air", "water", "deepwater", "sand-wall")
	proof["river_below_threshold_keeps"] = below.get("floor") == "dirt" and below.get("block") == "dirt-wall"
	var mismatch: Dictionary = state.source_river_noise_filter_apply_state("dirt-wall", "dirt", "air", true, 0.9, 0.0, 0.1, "sand", "water", "deepwater", "sand-wall")
	proof["river_target_mismatch_keeps"] = mismatch.get("floor") == "dirt" and mismatch.get("block") == "dirt-wall"
	var floor_air: Dictionary = state.source_river_noise_filter_apply_state("dirt-wall", "dirt", "air", true, 0.9, 0.0, 0.1, "air", "air", "deepwater", "sand-wall")
	proof["river_floor_air_then_floor2"] = floor_air.get("floor") == "deepwater" and floor_air.get("block") == "sand-wall"
	var non_solid: Dictionary = state.source_river_noise_filter_apply_state("conveyor", "dirt", "air", false, 0.9, 0.0, 0.1, "air", "water", "deepwater", "sand-wall")
	proof["river_non_solid_keeps_block"] = non_solid.get("floor") == "deepwater" and non_solid.get("block") == "conveyor"
	var below2: Dictionary = state.source_river_noise_filter_apply_state("dirt-wall", "dirt", "air", true, 0.05, 0.0, 0.1, "air", "water", "deepwater", "sand-wall")
	proof["river_below_threshold2_keeps_floor"] = below2.get("floor") == "water" and below2.get("block") == "sand-wall"
	var floor2_air: Dictionary = state.source_river_noise_filter_apply_state("dirt-wall", "dirt", "air", true, 0.9, 0.0, 0.1, "air", "water", "air", "sand-wall")
	proof["river_floor2_air_keeps_floor"] = floor2_air.get("floor") == "water" and floor2_air.get("block") == "sand-wall"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08RiverNoiseFilterApplyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
