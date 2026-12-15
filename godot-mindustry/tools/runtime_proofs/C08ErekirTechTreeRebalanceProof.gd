extends Node

const state := preload("res://src/game/SourceTechTreeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var units: Array = [{"is_erekir": true, "weapons": [{"bullet_id": 1, "damage": 100.0}, {"bullet_id": 2, "damage": 40.0}]}, {"is_erekir": false, "weapons": [{"bullet_id": 3, "damage": 100.0}]}]
	var r: Dictionary = state.source_erekir_tech_tree_rebalance_state(units, [], [])
	proof["erekir_tech_tree_rebalance_unit_weapons"] = r.get("ops").size() == 2 and r.get("bullet_damages").get(1) == 75.0 and r.get("bullet_damages").get(2) == 30.0 and r.get("balanced") == [1, 2]
	proof["erekir_tech_tree_rebalance_non_erekir_skipped"] = not r.get("bullet_damages").has(3)
	var blocks_gate: Array = [{"kind": "item_turret", "has_non_serpulo_requirement": false, "ammo_bullets": [{"bullet_id": 5, "damage": 100.0}]}]
	var rg: Dictionary = state.source_erekir_tech_tree_rebalance_state([], blocks_gate, [])
	proof["erekir_tech_tree_rebalance_turret_requirement_gate"] = rg.get("ops").is_empty() and rg.get("balanced").is_empty()
	var blocks_item: Array = [{"kind": "item_turret", "has_non_serpulo_requirement": true, "ammo_bullets": [{"bullet_id": 5, "damage": 100.0}, {"bullet_id": 6, "damage": 20.0}]}]
	var ri: Dictionary = state.source_erekir_tech_tree_rebalance_state([], blocks_item, [])
	proof["erekir_tech_tree_rebalance_item_turret_ammo"] = ri.get("bullet_damages").get(5) == 75.0 and ri.get("bullet_damages").get(6) == 15.0
	var blocks_liquid: Array = [{"kind": "continuous_liquid_turret", "has_non_serpulo_requirement": true, "ammo_bullets": [{"bullet_id": 7, "damage": 80.0}]}]
	var rl: Dictionary = state.source_erekir_tech_tree_rebalance_state([], blocks_liquid, [])
	proof["erekir_tech_tree_rebalance_continuous_liquid_ammo"] = rl.get("bullet_damages").get(7) == 60.0
	var blocks_cont: Array = [{"kind": "continuous_turret", "has_non_serpulo_requirement": true, "shoot_bullet": {"bullet_id": 8, "damage": 80.0}}]
	var rc: Dictionary = state.source_erekir_tech_tree_rebalance_state([], blocks_cont, [])
	proof["erekir_tech_tree_rebalance_continuous_shoot"] = rc.get("bullet_damages").get(8) == 60.0 and rc.get("ops").size() == 1
	var blocks_dup: Array = [{"kind": "continuous_turret", "has_non_serpulo_requirement": true, "shoot_bullet": {"bullet_id": 1, "damage": 75.0}}]
	var rd: Dictionary = state.source_erekir_tech_tree_rebalance_state(units, blocks_dup, [])
	proof["erekir_tech_tree_rebalance_balanced_once_across"] = rd.get("ops").size() == 3 and rd.get("ops")[2].get("added") == false and rd.get("bullet_damages").get(1) == 75.0 and rd.get("balanced") == [1, 2]
	proof["erekir_tech_tree_rebalance_result_shape"] = r.keys().size() == 3 and r.has("ops") and r.has("balanced") and r.has("bullet_damages")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ErekirTechTreeRebalanceProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
