extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var map_color := Color(0.5, 0.25, 1.0, 0.4)
	var no_drown: Dictionary = state.source_unit_type_apply_outline_color_state(0.0, true, map_color)
	proof["unit_type_apply_outline_no_drown_unchecked"] = no_drown.get("ops", [1]).is_empty() and no_drown.get("floor_checked") == false
	var no_floor: Dictionary = state.source_unit_type_apply_outline_color_state(0.5, false, map_color)
	proof["unit_type_apply_outline_drown_no_floor"] = no_floor.get("ops", [1]).is_empty() and no_floor.get("floor_checked") == true
	var drown: Dictionary = state.source_unit_type_apply_outline_color_state(0.5, true, map_color)
	var op: Array = drown.get("ops", [[]])[0]
	proof["unit_type_apply_outline_op_emitted"] = op[0] == "draw_color" and op[1] == Color.WHITE and is_equal_approx(float(op[3]), 0.45)
	proof["unit_type_apply_outline_color_scaled_08"] = (op[2] as Color).is_equal_approx(Color(0.4, 0.2, 0.8, 0.4))
	proof["unit_type_apply_outline_alpha_kept"] = is_equal_approx((op[2] as Color).a, 0.4)
	var boundary: Dictionary = state.source_unit_type_apply_outline_color_state(0.0, false, map_color)
	proof["unit_type_apply_outline_boundary_zero"] = boundary.get("ops", [1]).is_empty() and boundary.get("floor_checked") == false
	var negative: Dictionary = state.source_unit_type_apply_outline_color_state(-1.0, true, map_color)
	proof["unit_type_apply_outline_negative_drown"] = negative.get("ops", [1]).is_empty() and negative.get("floor_checked") == false
	proof["unit_type_apply_outline_keys"] = drown.keys() == ["ops", "floor_checked"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitTypeApplyOutlineColorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
