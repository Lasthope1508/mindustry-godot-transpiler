extends Node

const state := preload("res://src/game/SourceUniverseState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var present: Dictionary = {"values": [0, 5, 0, -3]}
	var r: Dictionary = state.source_universe_get_launch_resources_state(present)
	proof["get_launch_present"] = r.get("last_launch_resources") == {"values": [0, 5, 0, -3]}
	proof["get_launch_absent_empty"] = state.source_universe_get_launch_resources_state(null).get("last_launch_resources") == {"values": []}
	proof["get_launch_identity"] = is_same(r.get("last_launch_resources"), present)
	proof["get_launch_empty_present"] = state.source_universe_get_launch_resources_state({"values": []}).get("last_launch_resources") == {"values": []}
	proof["get_launch_values_preserved"] = present == {"values": [0, 5, 0, -3]}
	proof["get_launch_result_size"] = r.size() == 2
	var fresh_a: Dictionary = state.source_universe_get_launch_resources_state(null).get("last_launch_resources")
	var fresh_b: Dictionary = state.source_universe_get_launch_resources_state(null).get("last_launch_resources")
	proof["get_launch_absent_fresh"] = not is_same(fresh_a, fresh_b)
	proof["get_launch_key"] = r.get("settings_key") == "launch-resources-seq"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UniverseGetLaunchResourcesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
