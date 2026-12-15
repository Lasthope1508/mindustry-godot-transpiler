extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var fx: Dictionary = {"name": "apply"}
	var unit: Dictionary = {"x": 16.0, "y": 24.0}
	var effect: Dictionary = {"apply_effect": fx, "apply_color": "ffffff", "apply_extend": false, "parentize_apply_effect": false}
	var r: Dictionary = state.source_status_effect_applied_state(effect, unit, 60.0, false)
	proof["status_applied_fires_fresh"] = r.get("applied") == true and r.get("ops").size() == 1
	var r2: Dictionary = state.source_status_effect_applied_state(effect, unit, 60.0, true)
	proof["status_applied_extend_blocked"] = r2.get("applied") == false and r2.get("ops").is_empty()
	var effect2: Dictionary = {"apply_effect": fx, "apply_color": "ff0000", "apply_extend": true, "parentize_apply_effect": true}
	var r3: Dictionary = state.source_status_effect_applied_state(effect2, unit, 60.0, true)
	proof["status_applied_extend_allowed"] = r3.get("applied") == true and r3.get("ops").size() == 1
	proof["status_applied_parent_unit"] = is_same(r3.get("ops")[0].get("parent"), unit)
	proof["status_applied_parent_null"] = r.get("ops")[0].get("parent") == null
	proof["status_applied_position_rotation"] = r.get("ops")[0].get("x") == 16.0 and r.get("ops")[0].get("y") == 24.0 and r.get("ops")[0].get("rotation") == 0.0
	proof["status_applied_time_ignored"] = state.source_status_effect_applied_state(effect, unit, 999.0, false).get("ops") == r.get("ops")
	proof["status_applied_color_kept"] = r3.get("ops")[0].get("color") == "ff0000" and is_same(r3.get("ops")[0].get("effect"), fx)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08StatusEffectAppliedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
