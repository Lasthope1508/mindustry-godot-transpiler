extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var sector := {"name": "groundZero"}
	var r: Dictionary = state.source_world_load_sector_state(sector)
	proof["world_load_sector_ops"] = r.get("ops") == [["load_sector_params", sector, "new_world_params"]]
	proof["world_load_sector_identity"] = is_same(r.get("sector"), sector)
	proof["world_load_sector_op_identity"] = is_same(r.get("ops", [[null, null]])[0][1], sector)
	proof["world_load_sector_params_marker"] = r.get("ops", [[null, null, null]])[0][2] == "new_world_params"
	proof["world_load_sector_single_op"] = r.get("ops", []).size() == 1
	proof["world_load_sector_keys"] = r.keys() == ["ops", "sector"]
	proof["world_load_sector_repeatable"] = state.source_world_load_sector_state(sector).get("ops") == r.get("ops")
	proof["world_load_sector_not_empty"] = not r.get("ops", []).is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldLoadSectorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
