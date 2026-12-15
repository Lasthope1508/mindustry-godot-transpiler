extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- CoreSpawnFilter.apply(Tiles, GenerateInput) (N2785)
	var tiles: Array = [
		{"pos": 10, "team_is_default": true, "is_core": true, "is_center": true},
		{"pos": 11, "team_is_default": false, "is_core": true, "is_center": true},
		{"pos": 12, "team_is_default": true, "is_core": true, "is_center": false},
		{"pos": 13, "team_is_default": true, "is_core": false, "is_center": true},
		{"pos": 14, "team_is_default": true, "is_core": true, "is_center": true},
		{"pos": 15, "team_is_default": true, "is_core": true, "is_center": true},
	]
	var shuffled: Array = [14, 10, 15]
	var one: Dictionary = state.source_core_spawn_filter_apply_state(tiles, shuffled, 1)
	proof["core_collects_eligible_only"] = one.get("spawns") == [10, 14, 15]
	proof["core_keeps_first_shuffled"] = one.get("used") == 1 and not one.get("ops").has(["remove", 14])
	proof["core_removes_rest_in_shuffle_order"] = one.get("ops") == [["remove", 10], ["remove", 15]] and one.get("throws") == ""
	var many: Dictionary = state.source_core_spawn_filter_apply_state(tiles, shuffled, 99)
	proof["core_amount_above_size_keeps_all"] = many.get("used") == 3 and many.get("ops").is_empty()
	var zero: Dictionary = state.source_core_spawn_filter_apply_state(tiles, shuffled, 0)
	proof["core_amount_zero_removes_all"] = zero.get("used") == 0 and zero.get("ops") == [["remove", 14], ["remove", 10], ["remove", 15]]
	var empty: Dictionary = state.source_core_spawn_filter_apply_state([], [], 1)
	proof["core_empty_no_ops"] = empty.get("spawns").is_empty() and empty.get("used") == 0 and empty.get("ops").is_empty() and empty.get("throws") == ""
	var negative: Dictionary = state.source_core_spawn_filter_apply_state(tiles, shuffled, -2)
	proof["core_negative_amount_throws"] = negative.get("used") == -2 and negative.get("ops").is_empty() and negative.get("throws") == "IndexOutOfBoundsException"
	proof["core_input_not_mutated"] = tiles.size() == 6 and shuffled == [14, 10, 15]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08CoreSpawnFilterApplyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
