extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var unit: Dictionary = {"id": 7}
	var r: Dictionary = state.source_status_effect_update_state(2.0, 0.0, 5.0, true, 0.0, 0.5, true, false, true, false, 16.0, 3.0, 1.0, 2.0, 10.0, 20.0, "ff0000", true, unit)
	proof["status_effect_update_damage_pierce_continuous"] = r.get("ops").size() == 1 and r.get("ops")[0] == {"op": "damage_continuous_pierce", "amount": 2.0}
	var rh: Dictionary = state.source_status_effect_update_state(-3.0, 0.0, 5.0, true, 0.0, 0.5, true, false, true, false, 16.0, 3.0, 1.0, 2.0, 10.0, 20.0, "ff0000", true, unit)
	proof["status_effect_update_heal_scaled_delta"] = rh.get("ops").size() == 1 and rh.get("ops")[0].get("op") == "heal" and absf(rh.get("ops")[0].get("amount") - 1.5) < 0.000001
	var rz: Dictionary = state.source_status_effect_update_state(0.0, 0.0, 5.0, true, 4.0, 0.5, true, false, true, false, 16.0, 3.0, 1.0, 2.0, 10.0, 20.0, "ff0000", true, unit)
	proof["status_effect_update_zero_damage_no_op"] = rz.get("ops").is_empty() and rz.get("damage_time") == 4.0 and rz.get("chance_checked") == false
	var ri: Dictionary = state.source_status_effect_update_state(0.0, 10.0, 5.0, true, 8.0, 5.0, true, false, true, false, 16.0, 3.0, 1.0, 2.0, 10.0, 20.0, "ff0000", true, unit)
	proof["status_effect_update_interval_modulo_pierce"] = ri.get("damage_time") == 3.0 and ri.get("ops").size() == 1 and ri.get("ops")[0] == {"op": "damage_pierce", "amount": 5.0}
	var rb: Dictionary = state.source_status_effect_update_state(0.0, 10.0, 5.0, false, 1.0, 1.0, true, false, true, false, 16.0, 3.0, 1.0, 2.0, 10.0, 20.0, "ff0000", true, unit)
	proof["status_effect_update_interval_below_threshold"] = rb.get("damage_time") == 2.0 and rb.get("ops").is_empty()
	var rg: Dictionary = state.source_status_effect_update_state(0.0, 0.0, 5.0, true, 0.0, 1.0, false, false, false, false, 16.0, 3.0, 1.0, 2.0, 10.0, 20.0, "ff0000", true, unit)
	var rn: Dictionary = state.source_status_effect_update_state(0.0, 0.0, 5.0, true, 0.0, 1.0, false, true, true, false, 16.0, 3.0, 1.0, 2.0, 10.0, 20.0, "ff0000", true, unit)
	proof["status_effect_update_effect_gate_short_circuit"] = rg.get("chance_checked") == true and rg.get("fog_checked") == false and rg.get("ops").is_empty() and rn.get("chance_checked") == false and rn.get("ops").is_empty()
	var re: Dictionary = state.source_status_effect_update_state(0.0, 0.0, 5.0, true, 0.0, 1.0, false, false, true, false, 16.0, 3.0, 1.0, 2.0, 10.0, 20.0, "ff0000", true, unit)
	proof["status_effect_update_effect_at_parent"] = re.get("fog_checked") == true and re.get("ops").size() == 2 and re.get("ops")[1].get("op") == "effect_at" and re.get("ops")[1].get("x") == 11.0 and re.get("ops")[1].get("y") == 22.0 and is_same(re.get("ops")[1].get("parent"), unit)
	proof["status_effect_update_result_shape"] = r.keys().size() == 4 and r.has("ops") and r.has("damage_time") and r.has("chance_checked") and r.has("fog_checked")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08StatusEffectUpdateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
