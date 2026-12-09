extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Net.getPacketId(Packet) (N2651):
	# net/Net.java:
	# public static byte getPacketId(Packet packet){
	# int id = packetToId.get(packet.getClass(), -1);

	var to_id: Dictionary = {"Connect": 5}
	var result: Dictionary = state.source_net_get_packet_id_state("Connect", to_id)
	proof["get_packet_id_found"] = result.get("packet_id") == 5
	proof["get_packet_id_missing_is_minus_one"] = state.source_net_get_packet_id_state("Nope", to_id).get("packet_id") == -1
	proof["get_packet_id_zero"] = state.source_net_get_packet_id_state("Zero", {"Zero": 0}).get("packet_id") == 0
	proof["get_packet_id_empty_map_is_minus_one"] = state.source_net_get_packet_id_state("Connect", {}).get("packet_id") == -1
	proof["get_packet_id_one_key_envelope"] = result.size() == 1 and result.has("packet_id")
	proof["get_packet_id_result_is_int"] = typeof(result.get("packet_id")) == TYPE_INT
	var again: Dictionary = state.source_net_get_packet_id_state("Connect", to_id)
	proof["get_packet_id_deterministic"] = again == result
	var third: Dictionary = state.source_net_get_packet_id_state("Connect", to_id)
	proof["get_packet_id_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetGetPacketIdProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
