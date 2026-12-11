extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnitType.afterPatch() (N2687, core/src/mindustry/type/UnitType.java)
	var naval: Dictionary = state.source_unit_type_after_patch_state(true, true, false, false, false)
	proof["unit_type_after_patch_naval"] = naval.get("flowfield_path_type") == 2 and naval.get("path_cost") == "ControlPathfinder.costNaval" and naval.get("path_cost_id") == 3
	var legs: Dictionary = state.source_unit_type_after_patch_state(true, false, true, false, false)
	proof["unit_type_after_patch_legs"] = legs.get("flowfield_path_type") == 1 and legs.get("path_cost") == "ControlPathfinder.costLegs" and legs.get("path_cost_id") == 2
	var flying: Dictionary = state.source_unit_type_after_patch_state(true, false, false, true, false)
	proof["unit_type_after_patch_flying_ground_cost"] = flying.get("flowfield_path_type") == 4 and flying.get("path_cost") == "ControlPathfinder.costGround" and flying.get("path_cost_id") == 0
	var hovering: Dictionary = state.source_unit_type_after_patch_state(true, false, false, false, true)
	proof["unit_type_after_patch_hovering"] = hovering.get("flowfield_path_type") == 5 and hovering.get("path_cost") == "ControlPathfinder.costHover" and hovering.get("path_cost_id") == 1
	var ground: Dictionary = state.source_unit_type_after_patch_state(true, false, false, false, false)
	proof["unit_type_after_patch_ground"] = ground.get("flowfield_path_type") == 0 and ground.get("path_cost") == "ControlPathfinder.costGround" and ground.get("path_cost_id") == 0
	var both_flags: Dictionary = state.source_unit_type_after_patch_state(true, true, true, true, true)
	proof["unit_type_after_patch_naval_beats_legs"] = both_flags.get("flowfield_path_type") == 2 and both_flags.get("path_cost_id") == 3
	proof["unit_type_after_patch_requirements_nulled"] = naval.has("total_requirements") and naval.get("total_requirements") == null and naval.get("cached_requirements") == null and naval.get("first_requirements") == null
	proof["unit_type_after_patch_stats_reset"] = naval.get("stats_intialized") == false and naval.get("stats") == []

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitTypeAfterPatchProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
