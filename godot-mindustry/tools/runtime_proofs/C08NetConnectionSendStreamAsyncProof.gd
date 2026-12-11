extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NetConnection.sendStreamAsync(Streamable, ByteArrayOutputStream) (N2694): core/src/mindustry/net/NetConnection.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var stream: Dictionary = {"id": 7}
	var r: Dictionary = state.source_net_connection_send_stream_async_state(stream, PackedByteArray([1, 2, 255]))
	proof["send_async_stream_identity"] = is_same(r.get("stream"), stream)
	proof["send_async_data_bytes"] = r.get("data") == PackedByteArray([1, 2, 255])
	proof["send_async_dispatch"] = r.get("dispatch") == "send_stream"
	var via: Dictionary = state.source_net_connection_send_stream_data_state(stream, PackedByteArray([1, 2, 255]))
	proof["send_async_matches_data_variant"] = is_same(via.get("stream"), r.get("stream")) and via.get("data") == r.get("data") and via.get("dispatch") == r.get("dispatch")
	proof["send_async_empty_data"] = state.source_net_connection_send_stream_async_state(stream, PackedByteArray()).get("data").size() == 0
	proof["send_async_three_keys"] = r.size() == 3
	proof["send_async_data_is_packed"] = typeof(r.get("data")) == TYPE_PACKED_BYTE_ARRAY
	proof["send_async_stream_passthrough"] = state.source_net_connection_send_stream_async_state("tok", PackedByteArray()).get("stream") == "tok"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetConnectionSendStreamAsyncProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
