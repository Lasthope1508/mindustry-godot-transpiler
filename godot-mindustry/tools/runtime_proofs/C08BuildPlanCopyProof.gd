extends Node

const plan_state := preload("res://src/game/SourceBuildPlanState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var block: Dictionary = {"identity": "block"}
	var config: Dictionary = {"point": [2, -4]}
	var frame: Dictionary = {
		"x": -7, "y": 12, "rotation": 3, "block": block,
		"breaking": true, "config": config, "progress": 0.375,
		"initialized": true, "stuck": true, "cachedValid": true,
		"worldContext": false, "animScale": 0.625, "unrelated": 91,
	}
	# samePos compares x/y alone, independently of block/rotation/breaking.
	proof["same_pos_equal_coordinates_only"] = plan_state.source_build_plan_same_pos_state(frame, {"x": -7, "y": 12, "rotation": 1, "block": null, "breaking": false})["same_pos"]
	proof["same_pos_x_difference"] = not plan_state.source_build_plan_same_pos_state(frame, {"x": -6, "y": 12})["same_pos"]
	proof["same_pos_y_difference"] = not plan_state.source_build_plan_same_pos_state(frame, {"x": -7, "y": 11})["same_pos"]
	proof["same_pos_signed_coordinates"] = (
		plan_state.source_build_plan_same_pos_state({"x": 0, "y": -2147483648}, {"x": 0, "y": -2147483648})["same_pos"]
		and not plan_state.source_build_plan_same_pos_state({"x": -1, "y": 0}, {"x": 1, "y": 0})["same_pos"]
	)
	var copied: Dictionary = plan_state.source_build_plan_copy_state(frame)["copy"]
	proof["copy_preserves_nine_assigned_fields"] = (
		copied["x"] == -7 and copied["y"] == 12 and copied["rotation"] == 3
		and is_same(copied["block"], block) and copied["breaking"] == true
		and is_same(copied["config"], config) and copied["progress"] == 0.375
		and copied["initialized"] == true and copied["animScale"] == 0.625
	)
	proof["copy_new_top_level_identity"] = not is_same(copied, frame)
	copied["block"]["probe"] = 23
	proof["copy_block_reference_shared"] = is_same(copied["block"], frame["block"]) and frame["block"]["probe"] == 23
	copied["config"]["point"].append(9)
	proof["copy_config_reference_shared"] = is_same(copied["config"], frame["config"]) and frame["config"]["point"] == [2, -4, 9]
	proof["copy_source_values_unchanged"] = frame["x"] == -7 and frame["y"] == 12 and frame["stuck"] == true and frame["cachedValid"] == true and frame["worldContext"] == false
	proof["copy_omitted_flags_use_new_defaults"] = copied["stuck"] == false and copied["cachedValid"] == false and copied["worldContext"] == true
	proof["copy_ignores_unknown_frame_keys"] = copied.size() == 12 and not copied.has("unrelated")
	var zeros: Dictionary = plan_state.source_build_plan_copy_state({"x": 0, "y": 0, "rotation": 0, "block": null, "breaking": false, "config": null, "progress": 0.0, "initialized": false, "animScale": 0.0})["copy"]
	proof["copy_zero_false_null_values"] = zeros["x"] == 0 and zeros["y"] == 0 and zeros["rotation"] == 0 and zeros["block"] == null and zeros["breaking"] == false and zeros["config"] == null and zeros["progress"] == 0.0 and zeros["initialized"] == false and zeros["animScale"] == 0.0
	copied["x"] = 99
	copied["config"] = null
	proof["copy_top_level_mutation_isolated"] = frame["x"] == -7 and is_same(frame["config"], config)
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BuildPlanCopyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
