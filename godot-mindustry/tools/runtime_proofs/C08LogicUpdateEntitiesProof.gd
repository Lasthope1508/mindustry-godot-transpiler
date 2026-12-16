extends Node

const state := preload("res://src/game/SourceGameLoopRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0: Dictionary = state.source_logic_update_entities_state(65)
	proof["ue_default_65_update"] = r0.get("build_mode") == "update" and r0.get("ops").has(["build_update"])
	proof["ue_61_update"] = state.source_logic_update_entities_state(61).get("build_mode") == "update"
	var r2: Dictionary = state.source_logic_update_entities_state(60)
	proof["ue_60_fixed"] = r2.get("build_mode") == "fixed" and r2.get("ops").has(["build_fixed_update", 60])
	proof["ue_negative_fixed"] = state.source_logic_update_entities_state(-5).get("ops").has(["build_fixed_update", -5])
	proof["ue_ops_order"] = r0.get("ops") == [["perf_entity_begin"], ["groups_update_pooling"], ["bullet_update_physics"], ["unit_update_physics"], ["all_update"], ["perf_building_begin"], ["build_update"], ["perf_building_begin"], ["bullet_collide"], ["perf_entity_end"]]
	proof["ue_building_begin_twice"] = r0.get("ops").count(["perf_building_begin"]) == 2 and not r0.get("ops").has(["perf_building_end"])
	proof["ue_collide_before_entity_end"] = r0.get("ops").find(["bullet_collide"]) < r0.get("ops").find(["perf_entity_end"])
	proof["ue_physics_before_all"] = r0.get("ops").find(["bullet_update_physics"]) < r0.get("ops").find(["all_update"]) and r0.get("ops").find(["unit_update_physics"]) < r0.get("ops").find(["all_update"])
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LogicUpdateEntitiesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
