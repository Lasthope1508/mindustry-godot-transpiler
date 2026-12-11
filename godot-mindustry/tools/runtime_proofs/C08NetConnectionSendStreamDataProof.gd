extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NetConnection.sendStream(Streamable, ByteArrayOutputStream) (N2694): core/src/mindustry/net/NetConnection.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var stream: Dictionary = {"id": 9}
	var bytes := PackedByteArray([3, 0, 255, 128])
	var r: Dictionary = state.source_net_connection_send_stream_data_state(stream, bytes)
	proof["send_data_stream_identity"] = is_same(r.get("stream"), stream)
	proof["send_data_bytes"] = r.get("data") == PackedByteArray([3, 0, 255, 128])
	bytes[0] = 99
	proof["send_data_copy"] = r.get("data")[0] == 3
	proof["send_data_empty"] = state.source_net_connection_send_stream_data_state(stream, PackedByteArray()).get("data").size() == 0
	proof["send_data_dispatch"] = r.get("dispatch") == "send_stream"
	proof["send_data_three_keys"] = r.size() == 3
	proof["send_data_byte_255"] = r.get("data")[2] == 255
	proof["send_data_size"] = r.get("data").size() == 4

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetConnectionSendStreamDataProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
