extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Net.newPacket(byte) (N2614):
	# Net.java:78-79:
	# public static <T extends Packet> T newPacket(byte id){
	# return ((Prov<T>)packetProvs.get(id & 0xff)).get();
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.
	var types: Array = ["alpha", "beta", "gamma"]
	var result: Dictionary = state.source_net_new_packet_state(1, types)
	proof["new_packet_type_for_id_one"] = result.get("packet", {}).get("type") == "beta"
	var wrapped: Dictionary = state.source_net_new_packet_state(257, types)
	proof["new_packet_wraps_large_id"] = wrapped.get("packet", {}).get("type") == "beta"
	var negative: Dictionary = state.source_net_new_packet_state(-254, types)
	proof["new_packet_wraps_negative_id"] = negative.get("packet", {}).get("type") == "gamma"
	proof["new_packet_packet_is_dictionary"] = typeof(result.get("packet")) == TYPE_DICTIONARY
	proof["new_packet_returns_one_key_envelope"] = result.size() == 1 and result.has("packet")
	proof["new_packet_packet_has_type_key"] = result.get("packet", {}).has("type")
	var again: Dictionary = state.source_net_new_packet_state(1, types)
	proof["new_packet_deterministic"] = again == result
	var third: Dictionary = state.source_net_new_packet_state(1, types)
	proof["new_packet_stateless_across_calls"] = third == result
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetNewPacketProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
