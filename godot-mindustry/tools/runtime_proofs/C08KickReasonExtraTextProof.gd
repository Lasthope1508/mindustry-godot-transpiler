extends Node

const net_state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Packets.KickReason.extraText() (N2630):
# Packets.KickReason.extraText() (core/src/mindustry/net/Packets.java):
#     public String extraText(){
#         return Core.bundle.getOrNull("server.kicked." + name() + ".text");
# getOrNull returns null when the ".text" key is absent, so the frame value is Variant.

	proof["extra_text_present"] = net_state.source_kick_reason_extra_text_state("kick", "Spamming in chat.").get("extra_text") == "Spamming in chat."
	proof["extra_text_null"] = net_state.source_kick_reason_extra_text_state("kick", null).get("extra_text") == null
	proof["extra_text_banned"] = net_state.source_kick_reason_extra_text_state("banned", "Ban expires in 3 days.").get("extra_text") == "Ban expires in 3 days."
	proof["extra_text_server_restarting"] = net_state.source_kick_reason_extra_text_state("serverRestarting", "").get("extra_text") == ""
	var result: Dictionary = net_state.source_kick_reason_extra_text_state("vote", "Vote reason.")
	proof["extra_text_returns_string_or_null"] = typeof(result.get("extra_text")) == TYPE_STRING or typeof(result.get("extra_text")) == TYPE_NIL
	proof["extra_text_result_has_key"] = result.has("extra_text")
	proof["extra_text_result_size_one"] = result.size() == 1
	var null_result: Dictionary = net_state.source_kick_reason_extra_text_state("kick", null)
	proof["extra_text_null_is_nil"] = typeof(null_result.get("extra_text")) == TYPE_NIL

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08KickReasonExtraTextProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
