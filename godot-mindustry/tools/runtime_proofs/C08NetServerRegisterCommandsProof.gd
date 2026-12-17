extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _player(name: String, team: String = "sharded") -> Dictionary:
	return {"name": name, "admin": false, "is_local": false, "team": team, "uuid": "u-" + name, "last_ip": "ip-" + name, "id": 1, "con_present": true}


func _call(command: String, args: Array, player: Dictionary, players: Array, context: Dictionary = {}) -> Dictionary:
	var commands: Array = []
	for i in range(13):
		commands.append({"text": "cmd" + str(i), "param_text": "[p]", "description": "d" + str(i)})
	return state.source_net_server_register_commands_state(command, args, player, players, commands, context)


func _messages(result: Dictionary) -> Array:
	var out: Array = []
	for op in result.get("ops"):
		if op[0] == "send_message" or op[0] == "broadcast":
			out.append(op[op.size() - 1])
	return out


func _ready() -> void:
	var proof: Dictionary = {}
	var me := _player("me")
	var r0 := _call("", [], me, [me])
	proof["registrations_order"] = r0.get("registrations") == [["help", "[page]", "Lists all commands."], ["t", "<message...>", "Send a message only to your teammates."], ["a", "<message...>", "Send a message only to admins."], ["votekick", "[player] [reason...]", "Vote to kick a player with a valid reason."], ["vote", "<y/n/c>", "Vote to kick the current player. Admins can cancel the voting with 'c'."], ["sync", "", "Re-synchronize world state."]] and r0.get("ops")[3] == ["create_cooldowns"] and not r0.get("handled")
	var help2: String = str(_messages(_call("help", ["2"], me, [me]))[0])
	var help_bad: String = str(_messages(_call("help", ["x"], me, [me]))[0])
	var help_min: String = str(_messages(_call("help", ["-2147483648"], me, [me]))[0])
	var help_range: String = str(_messages(_call("help", ["4"], me, [me]))[0])
	var help_zero: String = str(_messages(_call("help", ["0"], me, [me]))[0])
	proof["help_paging"] = help2.begins_with("[orange]-- Commands Page[lightgray] 2[gray]/[lightgray]3[orange] --\n\n[orange] /cmd6") and help2.ends_with("/cmd11[white] [p][lightgray] - d11\n") and help_bad == "[scarlet]'page' must be a number." and help_min == help_bad and help_range == "[scarlet]'page' must be a number between[orange] 1[] and[orange] 3[scarlet]." and help_zero == help_range
	var mate := _player("mate")
	var foe := _player("foe", "crux")
	var boss := _player("boss")
	boss["admin"] = true
	var ctx := {"filtered_message": "hi", "formatted": "FMT", "team_color": "ff0", "admin_chat_color": "f0f"}
	var rt := _call("t", ["hi"], me, [me, mate, foe], ctx)
	var rt_null := _call("t", ["hi"], me, [me, mate], {"filtered_message": null, "formatted": "FMT", "team_color": "ff0"})
	var ra_denied := _call("a", ["hi"], me, [me, boss], ctx)
	var ra := _call("a", ["hi"], boss, [me, boss], ctx)
	proof["team_admin_chat"] = rt.get("ops").has(["send_message_from", "mate", "[#ff0]<T> FMT", "me", "hi"]) and not rt.get("ops").has(["send_message_from", "foe", "[#ff0]<T> FMT", "me", "hi"]) and _messages(rt_null).is_empty() and _messages(ra_denied) == ["[scarlet]You must be an admin to use this command."] and ra.get("ops").has(["send_message_from", "boss", "[#f0f]<A> FMT", "boss", "hi"]) and not ra.get("ops").has(["send_message_from", "me", "[#f0f]<A> FMT", "boss", "hi"])
	var p2 := _player("p2")
	p2["id"] = 2
	var p3 := _player("p3")
	p3["id"] = 3
	var trio := [me, p2, p3]
	var vk := func(args: Array, context: Dictionary) -> String:
		return _messages(_call("votekick", args, me, trio, context))[0]
	var local_me := _player("me")
	local_me["is_local"] = true
	proof["votekick_guards"] = vk.call([], {}) == "[scarlet]Vote-kick is disabled on this server." and _messages(_call("votekick", [], me, [me, p2], {"enable_votekick": true}))[0] == "[scarlet]At least 3 players are needed to start a votekick." and _messages(_call("votekick", [], local_me, trio, {"enable_votekick": true}))[0] == "[scarlet]Just kick them yourself if you're the host." and vk.call([], {"enable_votekick": true, "currently_kicking": {"target": "p2"}}) == "[scarlet]A vote is already in progress." and vk.call([], {"enable_votekick": true}) == "[orange]Players to kick: \n[lightgray] p2[accent] (#2)\n[lightgray] p3[accent] (#3)\n" and vk.call(["p2"], {"enable_votekick": true}) == "[orange]You need a valid reason to kick the player. Add a reason after the player name." and vk.call(["zz", "r"], {"enable_votekick": true}) == "[scarlet]No player [orange]'zz'[scarlet] found." and vk.call(["ME", "r"], {"enable_votekick": true}) == "[scarlet]You can't vote to kick yourself."
	var cooled := _call("votekick", ["#3", "grief"], me, trio, {"enable_votekick": true, "cooldown_ready": false, "vote_cooldown": 300})
	var kicked := _call("votekick", ["#3", "grief"], me, trio, {"enable_votekick": true, "cooldown_ready": true})
	proof["votekick_success_cooldown"] = _messages(cooled) == ["[scarlet]You must wait 5 minutes between votekicks."] and cooled.get("currently_kicking") == null and kicked.get("ops").has(["vote_session_vote", "p3", "me", 1]) and kicked.get("ops").has(["broadcast", "[lightgray]Reason:[orange] grief[lightgray]."]) and kicked.get("ops").has(["cooldown_reset", "u-me"]) and kicked.get("currently_kicking") == {"target": "p3"}
	var session := {"target": "p3", "target_team": "sharded", "voted": {"u-me": 1}}
	var vote_ctx := {"currently_kicking": session}
	proof["vote_guards"] = _messages(_call("vote", ["y"], me, trio, {}))[0] == "[scarlet]Nobody is being voted on." and _messages(_call("vote", ["y"], local_me, trio, vote_ctx))[0] == "[scarlet]Local players can't vote. Kick the player yourself instead." and _messages(_call("vote", ["YES"], me, trio, vote_ctx))[0] == "[scarlet]You've already voted yes. Sit down." and _messages(_call("vote", ["y"], p3, trio, {"currently_kicking": {"target": "p3", "target_team": "sharded", "voted": {}}}))[0] == "[scarlet]You can't vote on your own trial." and _messages(_call("vote", ["y"], foe, trio, {"currently_kicking": {"target": "p3", "target_team": "sharded", "voted": {}}}))[0] == "[scarlet]You can't vote for other teams." and _messages(_call("vote", ["maybe"], me, trio, {"currently_kicking": {"target": "p3", "target_team": "sharded", "voted": {}}}))[0] == "[scarlet]Vote either 'y' (yes) or 'n' (no)."
	var canceled := _call("vote", ["C"], boss, trio, vote_ctx)
	var cast := _call("vote", ["n"], me, trio, {"currently_kicking": {"target": "p3", "target_team": "sharded", "voted": {}}})
	proof["vote_cancel_and_cast"] = canceled.get("ops").has(["broadcast", "[lightgray]Vote canceled by admin[orange] boss[lightgray]."]) and canceled.get("ops").has(["task_cancel"]) and canceled.get("currently_kicking") == null and cast.get("ops").has(["vote_session_vote", "p3", "me", -1])
	var sync_local := _call("sync", [], local_me, trio, {"now_millis": 10000, "last_sync_time": 0})
	var sync_early := _call("sync", [], me, trio, {"now_millis": 4999, "last_sync_time": 0})
	var sync_edge := _call("sync", [], me, trio, {"now_millis": 5000, "last_sync_time": 0})
	proof["sync_command"] = _messages(sync_local) == ["[scarlet]Re-synchronizing as the host is pointless."] and _messages(sync_early) == ["[scarlet]You may only /sync every 5 seconds."] and sync_edge.get("ops").has(["world_data_begin", "me"]) and sync_edge.get("ops").has(["send_world_data", "me"]) and sync_edge.get("last_sync_time") == 5000
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerRegisterCommandsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
