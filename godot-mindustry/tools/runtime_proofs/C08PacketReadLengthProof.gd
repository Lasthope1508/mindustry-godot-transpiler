extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Packet.read(Reads, int) (N2694): core/src/mindustry/net/Packet.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var read: Dictionary = {"pos": 4}
	var r: Dictionary = state.source_packet_read_length_state(read, 128)
	proof["packet_read_identity"] = is_same(r.get("read"), read)
	proof["packet_read_length_passthrough"] = r.get("length") == 128
	proof["packet_read_negative_length"] = state.source_packet_read_length_state(read, -3).get("length") == -3
	proof["packet_read_zero_length"] = state.source_packet_read_length_state(read, 0).get("length") == 0
	proof["packet_read_dispatch"] = r.get("dispatch") == "read"
	proof["packet_read_three_keys"] = r.size() == 3
	proof["packet_read_null_read"] = state.source_packet_read_length_state(null, 1).get("read") == null
	proof["packet_read_length_is_int"] = typeof(r.get("length")) == TYPE_INT

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PacketReadLengthProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
