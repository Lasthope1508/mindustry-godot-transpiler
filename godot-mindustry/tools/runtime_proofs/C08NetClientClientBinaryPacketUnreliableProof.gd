extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var contents: Dictionary = {"bytes": [9]}
	var handlers_registry: Dictionary = {"a": ["h1", "h2", "h3"]}
	var r1: Dictionary = state.source_net_client_client_binary_packet_unreliable_state(handlers_registry, "a", contents)
	proof["delegates_visited"] = r1.get("visited") == ["h1", "h2", "h3"] and r1.get("handlers_found") == true
	proof["contents_identity"] = is_same(r1.get("contents"), contents)
	var r2: Dictionary = state.source_net_client_client_binary_packet_unreliable_state(handlers_registry, "zzz", contents)
	proof["missing_empty"] = r2.get("visited") == [] and r2.get("handlers_found") == false
	var r3: Dictionary = state.source_net_client_client_binary_packet_unreliable_state({"e": []}, "e", contents)
	proof["empty_found"] = r3.get("visited") == [] and r3.get("handlers_found") == true
	proof["order_kept"] = r1.get("visited")[0] == "h1" and r1.get("visited")[2] == "h3"
	proof["registry_not_mutated"] = handlers_registry.size() == 1 and not handlers_registry.has("zzz")
	var r4: Dictionary = state.source_net_client_client_binary_packet_reliable_state(handlers_registry, "a", contents)
	proof["matches_reliable"] = r4.get("visited") == r1.get("visited") and r4.get("handlers_found") == r1.get("handlers_found")
	var r5: Dictionary = state.source_net_client_client_binary_packet_unreliable_state(handlers_registry, "a", null)
	proof["null_contents"] = r5.get("contents") == null and r5.get("visited") == ["h1", "h2", "h3"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientClientBinaryPacketUnreliableProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
