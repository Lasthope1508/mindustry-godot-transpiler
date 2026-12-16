extends Node

const state := preload("res://src/game/SourceSectorInfoState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var buildings: Array = [{"emit_light": true, "light_radius": 10.0, "efficiency": 0.5}, {"emit_light": false, "light_radius": 99.0, "efficiency": 1.0}]
	var r0: Dictionary = state.source_sector_info_prepare_state(true, [5, 0, 7], 777, 0, 3600.0, 3, 10, true, false, [{"size": 2, "block": "core-shard"}, {"size": 3, "block": "core-foundation"}], 4000, 2, "groundZero", 100, 80, buildings, [4.0, 6.0], [{"item": 0, "mean": 5.0}, {"item": 1, "mean": 2.0}], [{"item": 0, "mean": 3.0}], [0.0], [0, 1], true)
	proof["prep_items_from_entity"] = r0.get("items") == [{"item": 0, "amount": 5}, {"item": 1, "amount": 0}, {"item": 2, "amount": 7}]
	proof["prep_spawn_position_once"] = r0.get("spawn_position") == 777
	var r1: Dictionary = state.source_sector_info_prepare_state(true, [1], 777, 12345, 3600.0, 3, 10, true, false, [{"size": 2, "block": "core-shard"}], 4000, 0, null, 100, 80, [], [], [], [], [1.0], [0], false)
	proof["prep_spawn_position_once"] = proof["prep_spawn_position_once"] and r1.get("spawn_position") == 12345
	var r2: Dictionary = state.source_sector_info_prepare_state(false, [5, 5], 777, 0, 3600.0, 3, 10, true, false, [], 4000, 0, null, 100, 80, [], [], [], [], [], [0], false)
	proof["prep_no_entity_air_core"] = r2.get("items") == [] and r2.get("has_core") == false and r2.get("best_core_type") == "air" and r2.get("storage_capacity") == 0 and r2.get("has_spawns") == false
	proof["prep_best_core_max_size"] = r0.get("best_core_type") == "core-foundation" and r0.get("has_core") == true and r0.get("storage_capacity") == 4000
	# light: 10*0.5 + 4/2 + 6/2 = 5 + 2 + 3 = 10
	proof["prep_light_coverage_sum"] = r0.get("light_coverage") == 10.0
	# production item0 capped 5->3; item1 raw missing -> inserted mean 0, capped 2->0
	proof["prep_production_capped_raw_inserted"] = r0.get("production") == [{"item": 0, "mean": 3.0}, {"item": 1, "mean": 0.0}] and r0.get("raw_production") == [{"item": 0, "mean": 3.0}, {"item": 1, "mean": 0.0}]
	# pads present but efficiency 0 -> export cleared; active pad keeps export
	proof["prep_export_cleared_no_active_pad"] = r0.get("export") == [] and r1.get("export") == [0] and r2.get("export") == []
	proof["prep_save_info_and_generator_ops"] = r0.get("ops") == [["save_info"], ["before_save_write"]] and r1.get("ops") == [["save_info"]]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorInfoPrepareProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
