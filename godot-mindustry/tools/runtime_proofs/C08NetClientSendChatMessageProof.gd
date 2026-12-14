extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var player := {"present": true, "con_present": true, "connect_age_ms": 5000, "has_connected": true, "is_added": true, "chat_rate_allow": true, "address": "1.2.3.4", "plain_name": "bob"}
	var r: Dictionary = state.source_net_client_send_chat_message_state(player, "hi\nthere", true, 100, "/", true, "noCommand", "hi there", false, "[bob] hi", null)
	proof["net_client_send_chat_message_ops"] = r.get("message") == "hi there" and r.get("ops") == [["fire_player_chat_event", "bob", "hithere"], ["handle_message", "hithere"], ["filter_message", "hithere"], ["send_message", "[bob] hi", "hi there"], ["log_info", "&fi@: @", "&lc" + "bob", "&lw" + "hi there"], ["call_send_message", "[bob] hi", "hi there"]]
	var spam := player.duplicate()
	spam["chat_rate_allow"] = false
	var r2: Dictionary = state.source_net_client_send_chat_message_state(spam, "x", true, 100, "/", false, "noCommand", "x", false, "f", null)
	proof["net_client_send_chat_message_spam_kick"] = r2.get("ops") == [["kick", "kick"], ["blacklist_dos", "1.2.3.4"]]
	var young := player.duplicate()
	young["connect_age_ms"] = 499
	proof["net_client_send_chat_message_young_return"] = state.source_net_client_send_chat_message_state(young, "x", true, 100, "/", false, "noCommand", "x", false, "f", null).get("ops") == []
	var rn: Dictionary = state.source_net_client_send_chat_message_state(player, null, true, 100, "/", false, "noCommand", null, false, "f", null)
	var rl: Dictionary = state.source_net_client_send_chat_message_state(player, "123456", true, 5, "/", false, "noCommand", "123456", false, "f", null)
	proof["net_client_send_chat_message_null_and_limit"] = rn.get("message") == null and rl.get("throws") == true and rl.get("error") == "Player has sent a message above the text limit."
	proof["net_client_send_chat_message_filtered_suppress"] = state.source_net_client_send_chat_message_state(player, "bad", true, 100, "/", false, "noCommand", null, false, "f", null).get("message") == null
	var rc: Dictionary = state.source_net_client_send_chat_message_state(player, "/nope", true, 100, "/", true, "unknownCommand", null, false, "f", "bad command")
	proof["net_client_send_chat_message_command_invalid"] = rc.get("ops", []).has(["player_send_message", "bad command"]) and rc.get("ops", [])[1] == ["log_info", "<&fi@: @&fr>", "&lk" + "bob", "&lw" + "/nope"]
	proof["net_client_send_chat_message_keys"] = r.keys() == ["ops", "message", "throws", "error"]
	proof["net_client_send_chat_message_repeatable"] = state.source_net_client_send_chat_message_state(player, "hi\nthere", true, 100, "/", true, "noCommand", "hi there", false, "[bob] hi", null).get("ops") == r.get("ops")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientSendChatMessageProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
