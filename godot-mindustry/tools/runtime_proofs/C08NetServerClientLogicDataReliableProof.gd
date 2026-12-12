extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var handlers_registry: Dictionary = {"a": ["h1", "h2"], "b": ["h3"], "n": null}
	var player: Dictionary = {"id": 5}
	var payload: Dictionary = {"x": 1}
	var r1: Dictionary = state.source_net_server_client_logic_data_reliable_state(handlers_registry, player, "a", payload)
	proof["visited_order"] = r1.get("visited") == ["h1", "h2"] and r1.get("handlers_found") == true
	proof["player_and_value"] = is_same(r1.get("player"), player) and is_same(r1.get("value"), payload)
	var r2: Dictionary = state.source_net_server_client_logic_data_reliable_state(handlers_registry, player, "zzz", payload)
	proof["missing_channel_empty"] = r2.get("visited") == [] and r2.get("handlers_found") == false
	var r3: Dictionary = state.source_net_server_client_logic_data_reliable_state({"e": []}, player, "e", payload)
	proof["empty_list_found"] = r3.get("visited") == [] and r3.get("handlers_found") == true
	var r4: Dictionary = state.source_net_server_client_logic_data_reliable_state(handlers_registry, player, "n", payload)
	proof["null_list_not_found"] = r4.get("visited") == [] and r4.get("handlers_found") == false
	proof["registry_not_mutated"] = handlers_registry.size() == 3 and not handlers_registry.has("zzz") and handlers_registry.get("b") == ["h3"]
	var r5: Dictionary = state.source_net_server_client_logic_data_reliable_state(handlers_registry, null, "a", null)
	proof["null_player_and_value"] = r5.get("player") == null and r5.get("value") == null and r5.get("visited") == ["h1", "h2"]
	var visited: Array = r1.get("visited")
	visited.append("hx")
	proof["visited_is_copy"] = handlers_registry.get("a") == ["h1", "h2"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerClientLogicDataReliableProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
