extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- EnemySpawnFilter.apply(Tiles, GenerateInput) (N2785)
	var tiles: Array = [
		{"pos": 20, "overlay": "spawn"},
		{"pos": 21, "overlay": "pebbles"},
		{"pos": 22, "overlay": "spawn"},
		{"pos": 23, "overlay": "air"},
		{"pos": 24, "overlay": "spawn"},
	]
	var shuffled: Array = [24, 20, 22]
	var one: Dictionary = state.source_enemy_spawn_filter_apply_state(tiles, shuffled, 1)
	proof["enemy_collects_spawn_overlay_only"] = one.get("spawns") == [20, 22, 24]
	proof["enemy_keeps_first_shuffled"] = one.get("used") == 1 and not one.get("ops").has(["clear_overlay", 24])
	proof["enemy_clears_rest_in_shuffle_order"] = one.get("ops") == [["clear_overlay", 20], ["clear_overlay", 22]] and one.get("throws") == ""
	var many: Dictionary = state.source_enemy_spawn_filter_apply_state(tiles, shuffled, 99)
	proof["enemy_amount_above_size_keeps_all"] = many.get("used") == 3 and many.get("ops").is_empty()
	var zero: Dictionary = state.source_enemy_spawn_filter_apply_state(tiles, shuffled, 0)
	proof["enemy_amount_zero_clears_all"] = zero.get("used") == 0 and zero.get("ops") == [["clear_overlay", 24], ["clear_overlay", 20], ["clear_overlay", 22]]
	var empty: Dictionary = state.source_enemy_spawn_filter_apply_state([], [], 1)
	proof["enemy_empty_no_ops"] = empty.get("spawns").is_empty() and empty.get("used") == 0 and empty.get("ops").is_empty() and empty.get("throws") == ""
	var negative: Dictionary = state.source_enemy_spawn_filter_apply_state(tiles, shuffled, -1)
	proof["enemy_negative_amount_throws"] = negative.get("used") == -1 and negative.get("ops").is_empty() and negative.get("throws") == "IndexOutOfBoundsException"
	proof["enemy_input_not_mutated"] = tiles.size() == 5 and shuffled == [24, 20, 22]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08EnemySpawnFilterApplyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
