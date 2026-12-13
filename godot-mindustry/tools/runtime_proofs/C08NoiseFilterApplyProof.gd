extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NoiseFilter.apply(GenerateInput) (N2748, maps/filters/NoiseFilter.java)
	var both: Dictionary = state.source_noise_filter_apply_state("dirt-wall", "dirt", "pebbles", false, 0.9, 0.5, "air", "stone", "stone-wall")
	proof["noise_sets_both"] = both.get("floor") == "stone" and both.get("block") == "stone-wall" and both.get("overlay") == "pebbles"
	var equal: Dictionary = state.source_noise_filter_apply_state("air", "dirt", "air", false, 0.5, 0.5, "air", "stone", "stone-wall")
	proof["noise_equal_threshold_keeps"] = equal.get("floor") == "dirt" and equal.get("block") == "air"
	var mismatch: Dictionary = state.source_noise_filter_apply_state("air", "dirt", "air", false, 0.9, 0.5, "sand", "stone", "stone-wall")
	proof["noise_target_mismatch_keeps"] = mismatch.get("floor") == "dirt" and mismatch.get("block") == "air"
	var block_match: Dictionary = state.source_noise_filter_apply_state("sand-wall", "dirt", "air", false, 0.9, 0.5, "sand-wall", "stone", "stone-wall")
	proof["noise_target_block_match"] = block_match.get("floor") == "stone" and block_match.get("block") == "stone-wall"
	var floor_air: Dictionary = state.source_noise_filter_apply_state("dirt-wall", "dirt", "air", false, 0.9, 0.5, "air", "air", "stone-wall")
	proof["noise_floor_air_keeps_floor"] = floor_air.get("floor") == "dirt" and floor_air.get("block") == "stone-wall"
	var block_air: Dictionary = state.source_noise_filter_apply_state("dirt-wall", "dirt", "air", false, 0.9, 0.5, "air", "stone", "air")
	proof["noise_block_air_keeps_block"] = block_air.get("floor") == "stone" and block_air.get("block") == "dirt-wall"
	var synthetic: Dictionary = state.source_noise_filter_apply_state("conveyor", "dirt", "air", true, 0.9, 0.5, "air", "stone", "stone-wall")
	proof["noise_synthetic_keeps_block"] = synthetic.get("floor") == "stone" and synthetic.get("block") == "conveyor"
	var in_air: Dictionary = state.source_noise_filter_apply_state("air", "dirt", "air", false, 0.9, 0.5, "air", "stone", "stone-wall")
	proof["noise_in_block_air_keeps"] = in_air.get("floor") == "stone" and in_air.get("block") == "air"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NoiseFilterApplyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
