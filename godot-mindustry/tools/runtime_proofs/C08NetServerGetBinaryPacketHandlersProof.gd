extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NetServer.getBinaryPacketHandlers(String) (N2691): core/src/mindustry/core/NetServer.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var reg: Dictionary = {"alpha": ["h1", "h2"]}
	var existing: Dictionary = state.source_net_server_get_binary_packet_handlers_state(reg, "alpha")
	proof["server_get_binary_packet_handlers_existing"] = existing.get("handlers") == ["h1", "h2"]
	proof["server_get_binary_packet_handlers_existing_identity"] = is_same(existing.get("handlers"), reg.get("alpha")) and is_same(existing.get("handlers"), existing.get("custom_binary_packet_handlers").get("alpha"))
	var missing: Dictionary = state.source_net_server_get_binary_packet_handlers_state(reg, "beta")
	proof["server_get_binary_packet_handlers_missing_empty"] = missing.get("handlers") == []
	proof["server_get_binary_packet_handlers_missing_inserted"] = missing.get("custom_binary_packet_handlers").has("beta") and missing.get("custom_binary_packet_handlers").size() == 2
	proof["server_get_binary_packet_handlers_missing_identity"] = is_same(missing.get("handlers"), missing.get("custom_binary_packet_handlers").get("beta"))
	proof["server_get_binary_packet_handlers_input_unmutated"] = reg.size() == 1 and not reg.has("beta")
	proof["server_get_binary_packet_handlers_keeps_others"] = missing.get("custom_binary_packet_handlers").get("alpha") == ["h1", "h2"]
	proof["server_get_binary_packet_handlers_two_keys"] = missing.size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerGetBinaryPacketHandlersProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
