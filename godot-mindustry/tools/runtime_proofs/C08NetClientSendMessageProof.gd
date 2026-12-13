extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r1: Dictionary = state.source_net_client_send_message_state("hello", true)
	proof["ops_order"] = r1.get("ops").size() == 2 and r1.get("ops")[0][0] == "add_message" and r1.get("ops")[0][1] == "hello"
	var r2: Dictionary = state.source_net_client_send_message_state("hello", false)
	proof["ui_absent_empty"] = r2.get("ops").is_empty() and r2.get("message") == "hello"
	proof["message_kept"] = r1.get("message") == "hello"
	var r3: Dictionary = state.source_net_client_send_message_state(null, true)
	proof["null_message_kept"] = r3.get("ops").size() == 2 and r3.get("ops")[0][1] == null and r3.get("message") == null
	var r4: Dictionary = state.source_net_client_send_message_state("", true)
	proof["empty_message_kept"] = r4.get("ops")[0][1] == ""
	proof["sound_second"] = r1.get("ops")[1][0] == "ui_chat_sound"
	proof["two_ops_only"] = r1.get("ops").size() == 2
	var r5: Dictionary = state.source_net_client_send_message_state("hello", true)
	proof["repeat_same"] = r5.get("ops") == r1.get("ops")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientSendMessageProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
