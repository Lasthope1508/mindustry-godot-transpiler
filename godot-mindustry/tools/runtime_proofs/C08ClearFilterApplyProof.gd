extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ClearFilter.apply(GenerateInput) (N2670):
	# maps/filters/ClearFilter.java:29-48. Blocks travel by name;
	# "air" is Blocks.air; isOverlay/isFloor flags are precomputed.

	# ignore guard: in.block is the ignored block, nothing changes.
	var guard_ignored: Dictionary = state.source_clear_filter_apply_state("dirt", "stone", "air", "stone", "air", "dirt", false, false, false)
	proof["clear_filter_apply_ignore_guard_blocks"] = guard_ignored == {"block": "dirt", "floor": "stone", "overlay": "air"}
	# replace is air and the overlay is the target: only the overlay goes to air.
	var air_overlay: Dictionary = state.source_clear_filter_apply_state("stone", "stone", "stone", "stone", "air", "air", false, false, false)
	proof["clear_filter_apply_replace_air_overlay"] = air_overlay == {"block": "stone", "floor": "stone", "overlay": "air"}
	# replace is air and the overlay is not the target: the block goes to air.
	var air_block: Dictionary = state.source_clear_filter_apply_state("stone", "grass", "air", "stone", "air", "air", false, false, false)
	proof["clear_filter_apply_replace_air_block"] = air_block == {"block": "air", "floor": "grass", "overlay": "air"}
	# replace is an overlay: the overlay is replaced.
	var repl_overlay: Dictionary = state.source_clear_filter_apply_state("stone", "grass", "air", "stone", "copper-ore", "air", false, true, false)
	proof["clear_filter_apply_replace_overlay"] = repl_overlay == {"block": "stone", "floor": "grass", "overlay": "copper-ore"}
	# replace is a floor: the floor is replaced.
	var repl_floor: Dictionary = state.source_clear_filter_apply_state("stone", "grass", "air", "stone", "sand", "air", false, false, true)
	proof["clear_filter_apply_replace_floor"] = repl_floor == {"block": "stone", "floor": "sand", "overlay": "air"}
	# replace is a plain block: the block is replaced.
	var repl_block: Dictionary = state.source_clear_filter_apply_state("stone", "grass", "air", "stone", "wall", "air", false, false, false)
	proof["clear_filter_apply_replace_block"] = repl_block == {"block": "wall", "floor": "grass", "overlay": "air"}
	# no tile matches the target: nothing changes.
	var no_match: Dictionary = state.source_clear_filter_apply_state("grass", "grass", "air", "stone", "air", "air", false, false, false)
	proof["clear_filter_apply_no_match_unchanged"] = no_match == {"block": "grass", "floor": "grass", "overlay": "air"}
	# the target is an overlay and the overlay matches: replace applies.
	var overlay_target: Dictionary = state.source_clear_filter_apply_state("stone", "grass", "ore", "ore", "air", "air", true, false, false)
	proof["clear_filter_apply_overlay_target_match"] = overlay_target == {"block": "stone", "floor": "grass", "overlay": "air"}

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ClearFilterApplyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
