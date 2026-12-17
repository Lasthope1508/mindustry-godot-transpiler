extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var cam: Array = [1.0, 0.0, 0.0, 0.0]
	var trans: Array = [0.0, 1.0, 0.0, 0.0]
	var absent: Dictionary = state.source_planet_render_sectors_state(false, 1.5, 10.0, null, Vector3(1, 2, 3), 0.0, Vector3(1, 1, 1), cam, trans)
	var absent_ops: Array = absent.get("ops", [])
	proof["planet_render_sectors_renderer_absent"] = absent_ops[0] == ["proj_mul_transform"] and not absent_ops.has(["renderer_render_sectors"])
	var present: Dictionary = state.source_planet_render_sectors_state(true, 1.5, 10.0, Vector3(4, 2, 3), Vector3(1, 2, 3), 0.0, Vector3.ZERO, cam, trans)
	var present_ops: Array = present.get("ops", [])
	proof["planet_render_sectors_renderer_present_order"] = present_ops[1] == ["renderer_render_sectors"] and present_ops[2][0] == "mouse_lerp"
	proof["planet_render_sectors_null_tile_zero_target"] = absent.get("mouse_target") == Vector3.ZERO
	proof["planet_render_sectors_tile_target_sub_rotate"] = (present.get("mouse_target") as Vector3).is_equal_approx(Vector3(3, 0, 0))
	proof["planet_render_sectors_mouse_lerp_value"] = (absent.get("mouse") as Vector3).is_equal_approx(Vector3(0.8, 0.8, 0.8)) and (present.get("mouse") as Vector3).is_equal_approx(Vector3(0.6, 0, 0))
	proof["planet_render_sectors_uniforms_order"] = present_ops[3] == ["shader_bind"] and present_ops[4] == ["set_uniform_matrix4", "u_proj", cam] and present_ops[5] == ["set_uniform_matrix4", "u_trans", trans] and present_ops[6] == ["shader_apply"] and present_ops[7] == ["mesh_render_lines"] and present.get("get_transform_calls") == 2
	proof["planet_render_sectors_scaled_radius"] = is_equal_approx(float(present.get("scaled_outline_rad", 0.0)), 15.0)
	proof["planet_render_sectors_keys"] = present.keys() == ["ops", "scaled_outline_rad", "mouse", "mouse_target", "get_transform_calls"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetRenderSectorsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
