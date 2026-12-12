extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r1: Dictionary = state.source_world_clear_buildings_state([{"build": "duo"}, {"build": "scatter"}])
	proof["removes_all_builds"] = r1.get("removed_builds") == ["duo", "scatter"] and r1.get("tiles") == [{"build": null}, {"build": null}]
	var r2: Dictionary = state.source_world_clear_buildings_state([null, {"build": "duo"}, null])
	proof["null_tiles_skipped"] = r2.get("removed_builds") == ["duo"] and r2.get("tiles") == [null, {"build": null}, null]
	var r3: Dictionary = state.source_world_clear_buildings_state([{"build": null}, {"build": "hail"}])
	proof["no_build_kept"] = r3.get("removed_builds") == ["hail"] and r3.get("removed_count") == 1
	var r4: Dictionary = state.source_world_clear_buildings_state([{"build": "c"}, {"build": "a"}, {"build": "b"}])
	proof["order_preserved"] = r4.get("removed_builds") == ["c", "a", "b"]
	var r5: Dictionary = state.source_world_clear_buildings_state([])
	proof["empty_tiles"] = r5.get("removed_builds") == [] and r5.get("tiles") == [] and r5.get("removed_count") == 0
	var input_tiles: Array = [{"build": "duo"}]
	state.source_world_clear_buildings_state(input_tiles)
	proof["input_not_mutated"] = input_tiles == [{"build": "duo"}]
	proof["count_matches"] = r4.get("removed_count") == 3
	var r6: Dictionary = state.source_world_clear_buildings_state([{"build": "duo", "floor": "stone"}])
	proof["other_keys_kept"] = r6.get("tiles") == [{"build": null, "floor": "stone"}]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldClearBuildingsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
