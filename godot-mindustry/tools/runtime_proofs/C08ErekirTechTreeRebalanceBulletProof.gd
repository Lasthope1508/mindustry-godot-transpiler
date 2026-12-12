extends Node

const state := preload("res://src/game/SourceTechTreeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ErekirTechTree.rebalanceBullet(BulletType) (N2724, core/src/mindustry/content/ErekirTechTree.java)
	var balanced: Array = [3]
	var r: Dictionary = state.source_erekir_tech_tree_rebalance_bullet_state(balanced, 7, 40.0)
	proof["erekir_tech_tree_rebalance_bullet_first_scales"] = r.get("damage") == 30.0
	proof["erekir_tech_tree_rebalance_bullet_added_true"] = r.get("added") == true
	var r2: Dictionary = state.source_erekir_tech_tree_rebalance_bullet_state(r.get("balanced", []), 7, r.get("damage"))
	proof["erekir_tech_tree_rebalance_bullet_second_untouched"] = r2.get("damage") == 30.0 and r2.get("added") == false
	proof["erekir_tech_tree_rebalance_bullet_set_grows"] = r.get("balanced") == [3, 7]
	var packed := PackedFloat32Array([0.1])
	packed[0] = packed[0] * 0.75
	proof["erekir_tech_tree_rebalance_bullet_float32"] = state.source_erekir_tech_tree_rebalance_bullet_state([], 1, 0.1).get("damage") == packed[0]
	proof["erekir_tech_tree_rebalance_bullet_zero_damage"] = state.source_erekir_tech_tree_rebalance_bullet_state([], 2, 0.0).get("damage") == 0.0
	proof["erekir_tech_tree_rebalance_bullet_input_untouched"] = balanced == [3]
	proof["erekir_tech_tree_rebalance_bullet_negative_damage"] = state.source_erekir_tech_tree_rebalance_bullet_state([], 4, -8.0).get("damage") == -6.0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ErekirTechTreeRebalanceBulletProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
