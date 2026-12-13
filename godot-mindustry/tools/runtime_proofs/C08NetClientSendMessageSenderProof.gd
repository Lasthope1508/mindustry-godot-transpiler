extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var player: Dictionary = {"id": 7}
	var r1: Dictionary = state.source_net_client_send_message_sender_state("[red]hi", "hi", player, true)
	proof["full_ops_order"] = r1.get("ops").size() == 5 and r1.get("ops")[0][0] == "add_message" and r1.get("ops")[1][0] == "ui_chat_sound" and r1.get("ops")[2][0] == "last_text" and r1.get("ops")[3][0] == "text_fade_time" and r1.get("ops")[4][0] == "player_chat_event"
	var r2: Dictionary = state.source_net_client_send_message_sender_state("m", "u", player, false)
	proof["ui_absent_sender_only"] = r2.get("ops").size() == 3 and r2.get("ops")[0][0] == "last_text"
	var r3: Dictionary = state.source_net_client_send_message_sender_state("m", "u", null, true)
	proof["null_player_no_sender_leg"] = r3.get("ops").size() == 2
	var r4: Dictionary = state.source_net_client_send_message_sender_state("m", null, player, true)
	proof["null_unformatted_no_sender_leg"] = r4.get("ops").size() == 2
	var r5: Dictionary = state.source_net_client_send_message_sender_state("m", null, null, false)
	proof["both_absent_empty"] = r5.get("ops").is_empty()
	proof["identity_kept"] = is_same(r1.get("player"), player) and is_same(r1.get("ops")[2][1], player) and is_same(r1.get("ops")[4][1], player)
	proof["fade_time_one"] = r1.get("ops")[3][2] == 1.0
	proof["message_kept"] = r1.get("message") == "[red]hi" and r1.get("unformatted") == "hi" and r1.get("ops")[0][1] == "[red]hi"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientSendMessageSenderProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
