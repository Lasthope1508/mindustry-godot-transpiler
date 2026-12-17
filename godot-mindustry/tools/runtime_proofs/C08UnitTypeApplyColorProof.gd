extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var heal_color := Color(0, 1, 0, 1)
	var stale := Color(0.1, 0.2, 0.3, 0.4)
	var map_color := Color(0.5, 0.25, 1.0, 0.4)
	var heal: Dictionary = state.source_unit_type_apply_color_state(true, heal_color, 0.8, 0.3, stale, 0.0, false, map_color, false, false)
	var heal_ops: Array = heal.get("ops", [])
	proof["unit_type_apply_color_heal_flash_lerp"] = heal_ops[0] == ["draw_color_reset"] and (heal_ops[1][1] as Color).is_equal_approx(Color.WHITE.lerp(heal_color, 0.5))
	var no_heal: Dictionary = state.source_unit_type_apply_color_state(false, heal_color, 0.8, 0.3, stale, 0.0, false, map_color, false, false)
	proof["unit_type_apply_color_no_heal_stale_c1"] = (no_heal.get("ops", [[], []])[1][1] as Color) == stale
	proof["unit_type_apply_color_alpha_max_hit"] = is_equal_approx(float(no_heal.get("mixcol_alpha", -1.0)), 0.3)
	var clamped: Dictionary = state.source_unit_type_apply_color_state(true, heal_color, 2.0, 0.3, stale, 0.0, false, map_color, false, false)
	proof["unit_type_apply_color_alpha_heal_clamped"] = is_equal_approx(float(clamped.get("mixcol_alpha", -1.0)), 1.0)
	var drown: Dictionary = state.source_unit_type_apply_color_state(false, heal_color, 0.0, 0.0, stale, 0.5, true, map_color, false, false)
	var drown_ops: Array = drown.get("ops", [])
	proof["unit_type_apply_color_drown_mixcol_083"] = drown_ops.size() == 3 and (drown_ops[2][1] as Color).is_equal_approx(Color(0.415, 0.2075, 0.83, 0.4)) and is_equal_approx(float(drown_ops[2][2]), 0.45) and drown.get("floor_checked") == true
	var overlays: Dictionary = state.source_unit_type_apply_color_state(false, heal_color, 0.0, 0.0, stale, 0.0, false, map_color, true, true)
	proof["unit_type_apply_color_overlays_both"] = overlays.get("ops", []).has(["check_apply_selection"]) and overlays.get("overlays_checked") == true
	var no_renderer: Dictionary = state.source_unit_type_apply_color_state(false, heal_color, 0.0, 0.0, stale, 0.0, false, map_color, false, true)
	proof["unit_type_apply_color_overlays_short_circuit"] = not no_renderer.get("ops", []).has(["check_apply_selection"]) and no_renderer.get("overlays_checked") == false
	proof["unit_type_apply_color_keys"] = heal.keys() == ["ops", "tmp_c1", "mixcol_alpha", "floor_checked", "overlays_checked"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitTypeApplyColorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
