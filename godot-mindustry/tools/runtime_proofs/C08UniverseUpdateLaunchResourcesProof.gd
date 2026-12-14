extends Node

const state := preload("res://src/game/SourceUniverseState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var stacks: Dictionary = {"values": [["copper", 10]]}
	var r: Dictionary = state.source_universe_update_launch_resources_state(stacks)
	proof["universe_update_launch_resources_identity"] = is_same(r.get("last_launch_resources"), stacks)
	proof["universe_update_launch_resources_key"] = r.get("settings_key") == "launch-resources-seq"
	proof["universe_update_launch_resources_ops"] = r.get("ops") == [["put_json", "launch-resources-seq", stacks]]
	var empty: Dictionary = {"values": []}
	var r2: Dictionary = state.source_universe_update_launch_resources_state(empty)
	proof["universe_update_launch_resources_empty"] = is_same(r2.get("last_launch_resources"), empty)
	var r3: Dictionary = state.source_universe_update_launch_resources_state(null)
	proof["universe_update_launch_resources_null_stacks"] = r3.get("last_launch_resources") == null and r3.get("settings_key") == "launch-resources-seq"
	proof["universe_update_launch_resources_single_op"] = r.get("ops", []).size() == 1
	proof["universe_update_launch_resources_op_name"] = r.get("ops", [[]])[0][0] == "put_json"
	proof["universe_update_launch_resources_op_stacks"] = is_same(r.get("ops", [[null, null, null]])[0][2], stacks)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UniverseUpdateLaunchResourcesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
