extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var color := Color(0.25, 0.5, 0.75, 1.0)
	var corners: Array = [Vector3(1, 0, 0), Vector3(0, 1, 0), Vector3(0, 0, 1)]
	var filled: Dictionary = state.source_planet_fill_state(1.5, 10.0, 0.5, corners, Vector3(1, 1, 1), color)
	proof["planet_fill_rr_value"] = is_equal_approx(float(filled.get("rr", 0.0)), 15.5)
	proof["planet_fill_tri_count_wrap"] = filled.get("tri_count") == 3 and filled.get("ops", []).size() == 3
	var first_tri: Array = filled.get("ops", [[]])[0]
	proof["planet_fill_vertices_set_length"] = first_tri[0] == "tri" and is_equal_approx((first_tri[1] as Vector3).length(), 15.5) and is_equal_approx((first_tri[2] as Vector3).length(), 15.5) and is_equal_approx((first_tri[3] as Vector3).length(), 15.5)
	var zero: Dictionary = state.source_planet_fill_state(1.0, 10.0, 0.0, [Vector3.ZERO, Vector3(1, 0, 0)], Vector3(0, 1, 0), color)
	proof["planet_fill_zero_corner_kept"] = zero.get("ops", [[null, Vector3.ONE]])[0][1] == Vector3.ZERO
	var empty: Dictionary = state.source_planet_fill_state(1.0, 10.0, 0.0, [], Vector3(0, 1, 0), color)
	proof["planet_fill_empty_corners_no_ops"] = empty.get("tri_count") == 0 and empty.get("ops", [1]).is_empty()
	proof["planet_fill_color_passthrough"] = first_tri[4] == color
	var negative: Dictionary = state.source_planet_fill_state(1.0, 10.0, -2.5, corners, Vector3(1, 0, 0), color)
	proof["planet_fill_negative_offset"] = is_equal_approx(float(negative.get("rr", 0.0)), 7.5)
	proof["planet_fill_keys"] = filled.keys() == ["rr", "ops", "tri_count"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetFillProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
