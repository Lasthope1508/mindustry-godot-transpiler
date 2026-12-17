extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var tiles: Array = [{"x": 0, "y": 0, "block_is_core": false, "team": "wave", "overlay_spawn": true, "build_present": false, "build_health": 0.0, "block_size": 1, "floor_solid": false, "floor_liquid": false, "solid": false, "synthetic": false}, {"x": 1, "y": 0, "block_is_core": false, "team": "default", "overlay_spawn": false, "build_present": true, "build_health": 10.0, "block_size": 1, "floor_solid": false, "floor_liquid": false, "solid": true, "synthetic": true}, {"x": 2, "y": 0, "block_is_core": true, "team": "default", "overlay_spawn": false, "build_present": true, "build_health": 100.0, "block_size": 1, "floor_solid": false, "floor_liquid": false, "solid": true, "synthetic": true}]
	var r: Dictionary = state.source_sector_damage_apply_state(0.5, 3, 1, tiles, true, "2,0", {"0,0": ["0,0", "1,0", "2,0"]}, {})
	proof["sector_damage_frontier"] = r.get("frontier") == ["0,0"] and r.get("values").get("0,0") == 12.0
	var nc: Dictionary = state.source_sector_damage_apply_state(0.1, 3, 1, tiles, false, "2,0", {"0,0": ["0,0"]}, {})
	proof["sector_damage_no_core_no_path"] = not nc.get("ops").has(["add_plan_remove", "1,0"])
	proof["sector_damage_removal_target"] = r.get("ops").has(["add_plan_remove", "1,0"])
	var full: Dictionary = state.source_sector_damage_apply_state(1.0, 3, 1, tiles, true, "2,0", {"0,0": ["0,0", "1,0", "2,0"]}, {})
	proof["sector_damage_full_kills_cores"] = full.get("ops").has(["remove_core", "2,0"])
	proof["sector_damage_propagation_damage"] = r.get("final_health").get("1,0") < 10.0
	proof["sector_damage_core_clamp"] = full.get("final_health").get("2,0") >= 1.0
	var low: Dictionary = state.source_sector_damage_apply_state(0.1, 3, 1, tiles, true, "2,0", {"0,0": ["0,0", "1,0", "2,0"]}, {})
	proof["sector_damage_low_fraction_no_phase2"] = low.get("peak") == 0 and low.get("values").get("0,0") == PackedFloat32Array([PackedFloat32Array([0.1])[0] * 24.0])[0]
	proof["sector_damage_keys"] = r.keys() == ["frontier", "values", "ops", "peak", "final_health", "falloff"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorDamageApplyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
