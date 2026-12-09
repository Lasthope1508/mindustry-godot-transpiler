extends Node

const net_state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Packets.KickReason.toString() (N2630):
# Packets.KickReason.toString() (core/src/mindustry/net/Packets.java):
#     public String toString(){
#         return Core.bundle.get("server.kicked." + name());
# Bundle lookup, precomputed by the frame as localized; the enum name itself (reason_name) only selects which bundle key was read.

	proof["to_string_kick"] = net_state.source_kick_reason_to_string_state("kick", "You have been kicked.").get("to_string") == "You have been kicked."
	proof["to_string_client_outdated"] = net_state.source_kick_reason_to_string_state("clientOutdated", "Your client is outdated.").get("to_string") == "Your client is outdated."
	proof["to_string_banned"] = net_state.source_kick_reason_to_string_state("banned", "You are banned.").get("to_string") == "You are banned."
	proof["to_string_gameover"] = net_state.source_kick_reason_to_string_state("gameover", "Game over.").get("to_string") == "Game over."
	proof["to_string_server_restarting"] = net_state.source_kick_reason_to_string_state("serverRestarting", "The server is restarting.").get("to_string") == "The server is restarting."
	var result: Dictionary = net_state.source_kick_reason_to_string_state("vote", "Vote kicked.")
	proof["to_string_returns_string"] = typeof(result.get("to_string")) == TYPE_STRING
	proof["to_string_result_has_key"] = result.has("to_string")
	proof["to_string_result_size_one"] = result.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08KickReasonToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
