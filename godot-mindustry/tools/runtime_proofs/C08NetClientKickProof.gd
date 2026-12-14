extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_net_client_kick_state({"is_server_restarting": false, "quiet": false, "extra_text": null, "reason_text": "kicked"})
	proof["net_client_kick_ops"] = r.get("ops") == [["disconnect_quietly"], ["logic_reset"], ["show_text", "@disconnect", "kicked"], ["loadfrag_hide"]]
	var rr: Dictionary = state.source_net_client_kick_state({"is_server_restarting": true, "quiet": false, "extra_text": null, "reason_text": "restart"})
	proof["net_client_kick_restarting_no_hide"] = rr.get("reconnect") == true and not rr.get("ops", []).has(["loadfrag_hide"])
	proof["net_client_kick_quiet"] = state.source_net_client_kick_state({"quiet": true, "reason_text": "q"}).get("shown") == false
	proof["net_client_kick_extra_text"] = state.source_net_client_kick_state({"quiet": false, "extra_text": "details", "reason_text": "why"}).get("ops", []).has(["show_text", "why", "details"])
	proof["net_client_kick_disconnect_title"] = r.get("ops", [])[2][1] == "@disconnect"
	proof["net_client_kick_keys"] = r.keys() == ["ops", "reconnect", "shown"]
	proof["net_client_kick_repeatable"] = state.source_net_client_kick_state({"quiet": false, "extra_text": null, "reason_text": "kicked"}).get("ops") == r.get("ops")
	proof["net_client_kick_not_empty"] = not r.get("ops", []).is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientKickProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
