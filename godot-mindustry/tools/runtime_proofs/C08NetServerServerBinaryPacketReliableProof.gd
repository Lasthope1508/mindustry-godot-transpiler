extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var handlers_registry: Dictionary = {"a": ["h1", "h2"], "b": ["h3"]}
	var player: Dictionary = {"id": 5}
	var bytes: PackedByteArray = PackedByteArray([1, 2, 255])
	var r1: Dictionary = state.source_net_server_server_binary_packet_reliable_state(handlers_registry, player, "a", bytes)
	proof["visited_order"] = r1.get("visited") == ["h1", "h2"] and r1.get("handlers_found") == true
	proof["player_and_bytes"] = is_same(r1.get("player"), player) and r1.get("contents") == bytes
	var r2: Dictionary = state.source_net_server_server_binary_packet_reliable_state(handlers_registry, player, "zzz", bytes)
	proof["missing_type_empty"] = r2.get("visited") == [] and r2.get("handlers_found") == false
	var r3: Dictionary = state.source_net_server_server_binary_packet_reliable_state({"e": []}, player, "e", bytes)
	proof["empty_list_found"] = r3.get("visited") == [] and r3.get("handlers_found") == true
	proof["other_type_untouched"] = handlers_registry.get("b") == ["h3"]
	proof["registry_not_mutated"] = handlers_registry.size() == 2 and not handlers_registry.has("zzz")
	var r4: Dictionary = state.source_net_server_server_binary_packet_reliable_state(handlers_registry, null, "a", null)
	proof["null_player_and_contents"] = r4.get("player") == null and r4.get("contents") == null and r4.get("visited") == ["h1", "h2"]
	var visited: Array = r1.get("visited")
	visited.append("hx")
	proof["visited_is_copy"] = handlers_registry.get("a") == ["h1", "h2"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerServerBinaryPacketReliableProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
