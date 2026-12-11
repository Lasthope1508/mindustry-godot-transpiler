extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NetServer.addBinaryPacketHandler(String, Cons2<Player, byte[]>) (N2691): core/src/mindustry/core/NetServer.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var reg: Dictionary = {"alpha": ["h1"]}
	var added: Dictionary = state.source_net_server_add_binary_packet_handler_state(reg, "beta", "h2").get("custom_binary_packet_handlers")
	proof["server_add_binary_packet_handler_new_type"] = added.get("beta") == ["h2"] and added.get("alpha") == ["h1"]
	var appended: Dictionary = state.source_net_server_add_binary_packet_handler_state(reg, "alpha", "h2").get("custom_binary_packet_handlers")
	proof["server_add_binary_packet_handler_append_existing"] = appended.get("alpha") == ["h1", "h2"]
	proof["server_add_binary_packet_handler_input_unmutated"] = reg.size() == 1 and reg.get("alpha") == ["h1"]
	proof["server_add_binary_packet_handler_keeps_others"] = appended.size() == 1 and added.size() == 2
	var ordered: Dictionary = state.source_net_server_add_binary_packet_handler_state(appended, "alpha", "h3").get("custom_binary_packet_handlers")
	proof["server_add_binary_packet_handler_order"] = ordered.get("alpha") == ["h1", "h2", "h3"]
	var null_h: Dictionary = state.source_net_server_add_binary_packet_handler_state(reg, "gamma", null).get("custom_binary_packet_handlers")
	proof["server_add_binary_packet_handler_null_handler"] = null_h.get("gamma").size() == 1 and null_h.get("gamma")[0] == null
	proof["server_add_binary_packet_handler_result_is_new"] = not is_same(added, reg) and not is_same(appended.get("alpha"), reg.get("alpha"))
	proof["server_add_binary_packet_handler_one_key"] = state.source_net_server_add_binary_packet_handler_state(reg, "beta", "h2").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerAddBinaryPacketHandlerProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
