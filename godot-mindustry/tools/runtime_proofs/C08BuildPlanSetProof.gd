extends Node

const plan_state := preload("res://src/game/SourceBuildPlanState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var config: Dictionary = {"point": [3, -5]}
	var extension: Dictionary = {"marker": "receiver"}
	var old_block: Dictionary = {"rotate": false, "lockRotation": true}
	var selected_extension: Dictionary = {"marker": "selected"}
	var selected: Dictionary = {"rotate": true, "lockRotation": false, "extension": selected_extension}
	# Full existing receiver. Omitted-by-copy fields deliberately differ from
	# N3000's copy defaults; set must preserve them rather than initialize them.
	var frame: Dictionary = {
		"x": 1, "y": 2, "rotation": 3, "block": old_block,
		"breaking": true, "config": config, "progress": 0.625,
		"initialized": true, "stuck": true, "cachedValid": true,
		"worldContext": false, "animScale": 0.375, "extension": extension,
	}
	var alias: Dictionary = frame
	var returned: Dictionary = plan_state.source_build_plan_set_state(frame, -7, 12, 9, selected)["plan"]
	proof["set_updates_coordinates"] = frame["x"] == -7 and frame["y"] == 12
	proof["set_clears_breaking"] = frame["breaking"] == false
	proof["set_returns_receiver_identity"] = is_same(returned, frame) and is_same(returned, alias)
	proof["set_assigns_selected_block_identity"] = is_same(returned["block"], selected)
	proof["set_uses_selected_not_old_block_flags"] = frame["rotation"] == 9 and old_block == {"rotate": false, "lockRotation": true}
	proof["set_does_not_mutate_selected_block"] = selected.size() == 3 and selected["rotate"] == true and selected["lockRotation"] == false and is_same(selected["extension"], selected_extension) and selected_extension["marker"] == "selected"
	frame["breaking"] = true
	var nulled: Dictionary = plan_state.source_build_plan_set_state(frame, 0, -4, -99, null)["plan"]
	proof["null_block_retains_rotation"] = nulled["rotation"] == 9
	proof["null_block_clears_block_without_property_reads"] = nulled["block"] == null and nulled["x"] == 0 and nulled["y"] == -4 and nulled["breaking"] == false
	# Explicit expected outcomes for all four field combinations, including
	# values outside0..3. No modulo/clamp is introduced by BuildPlan.set.
	var cases: Array = [
		{"rotate": false, "lockRotation": false, "expected": -7},
		{"rotate": false, "lockRotation": true, "expected": 0},
		{"rotate": true, "lockRotation": false, "expected": -7},
		{"rotate": true, "lockRotation": true, "expected": -7},
	]
	var matrix_ok: bool = true
	for case in cases:
		var selected_case: Dictionary = {"rotate": case["rotate"], "lockRotation": case["lockRotation"]}
		var matrix: Dictionary = plan_state.source_build_plan_set_state(frame, 5, -6, -7, selected_case)["plan"]
		matrix_ok = matrix_ok and matrix["rotation"] == case["expected"] and is_same(matrix["block"], selected_case) and is_same(matrix, frame)
	proof["set_all_four_flag_combinations"] = matrix_ok
	var unlocked: Dictionary = {"rotate": false, "lockRotation": false}
	var large: Dictionary = plan_state.source_build_plan_set_state(frame, 0, 0, 13, unlocked)["plan"]
	var large_ok: bool = large["rotation"] == 13
	var negative: Dictionary = plan_state.source_build_plan_set_state(frame, 0, 0, -11, selected)["plan"]
	proof["set_negative_and_greater_than_three_rotation"] = large_ok and negative["rotation"] == -11
	proof["set_preserves_all_seven_fields"] = is_same(frame["config"], config) and frame["progress"] == 0.625 and frame["initialized"] == true and frame["stuck"] == true and frame["cachedValid"] == true and frame["worldContext"] == false and frame["animScale"] == 0.375
	proof["set_preserves_config_and_extension_identity"] = is_same(frame["config"], config) and frame["config"]["point"] == [3, -5] and is_same(frame["extension"], extension) and frame["extension"]["marker"] == "receiver" and frame.size() == 13
	proof["set_repeated_calls_reuse_receiver"] = is_same(nulled, frame) and is_same(large, frame) and is_same(negative, frame) and is_same(alias, frame) and is_same(alias["block"], selected) and alias["rotation"] == -11
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BuildPlanSetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
