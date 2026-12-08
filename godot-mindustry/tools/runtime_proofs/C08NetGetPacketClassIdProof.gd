extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Net.getPacketClassId(Class) (N2614):
	# Net.java:68-69:
	# public static byte getPacketClassId(Class<?> c){
	# return (byte)packetToId.get(c, -1);
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.
	var result: Dictionary = state.source_net_get_packet_class_id_state("ConnectPacket", 5)
	proof["get_packet_class_id_returns_id_for_known_class"] = result.get("packet_class_id") == 5
	var unknown: Dictionary = state.source_net_get_packet_class_id_state("NoSuchPacket", -1)
	proof["get_packet_class_id_minus_one_for_unknown_class"] = unknown.get("packet_class_id") == -1
	var wrapped: Dictionary = state.source_net_get_packet_class_id_state("BigPacket", 200)
	proof["get_packet_class_id_wraps_200_to_negative_56"] = wrapped.get("packet_class_id") == -56
	proof["get_packet_class_id_is_int"] = typeof(result.get("packet_class_id")) == TYPE_INT
	proof["get_packet_class_id_returns_one_key_envelope"] = result.size() == 1 and result.has("packet_class_id")
	proof["get_packet_class_id_result_has_packet_class_id_key"] = result.has("packet_class_id")
	var again: Dictionary = state.source_net_get_packet_class_id_state("ConnectPacket", 5)
	proof["get_packet_class_id_deterministic"] = again == result
	var third: Dictionary = state.source_net_get_packet_class_id_state("ConnectPacket", 5)
	proof["get_packet_class_id_stateless_across_calls"] = third == result
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetGetPacketClassIdProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
