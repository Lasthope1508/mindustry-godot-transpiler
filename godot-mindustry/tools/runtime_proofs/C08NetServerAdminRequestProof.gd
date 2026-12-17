extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _player() -> Dictionary:
	return {"admin": true, "is_local": false, "plain_name": "Root", "uuid": "u-root", "con_present": true, "con_address": "1.2.3.4"}


func _other() -> Dictionary:
	return {"admin": false, "is_self": false, "plain_name": "Bob", "uuid": "u-bob", "con_present": true, "con_uuid": "u-bob", "con_address": "5.6.7.8", "locale": "en", "con_modclient": false, "con_mobile": true}


func _stats() -> Dictionary:
	return {"times_joined": 3, "times_kicked": 1, "ips": ["5.6.7.8"], "names": ["Bob", "Bobby"]}


func _ready() -> void:
	var proof: Dictionary = {}
	var denied_player := _player()
	denied_player["admin"] = false
	var denied := state.source_net_server_admin_request_state(denied_player, _other(), "kick", null, _stats())
	var denied_null := state.source_net_server_admin_request_state(denied_player, null, "ban", null, _stats())
	proof["admin_request_denied"] = denied.get("outcome") == "denied" and denied.get("is_local_checked") and denied.get("ops").size() == 1 and denied.get("ops")[0][0] == "warn" and denied.get("ops")[0][3] == "1.2.3.4" and denied.get("ops")[0][4] == "kick" and denied.get("ops")[0][5] == "Bob" and denied_null.get("ops")[0][5] == null
	var local_player := _player()
	local_player["admin"] = false
	local_player["is_local"] = true
	var admin_other := _other()
	admin_other["admin"] = true
	var invalid := state.source_net_server_admin_request_state(_player(), admin_other, "kick", null, _stats())
	var invalid_null := state.source_net_server_admin_request_state(_player(), null, "kick", null, _stats())
	var self_admin := _other()
	self_admin["admin"] = true
	self_admin["is_self"] = true
	var self_kick := state.source_net_server_admin_request_state(local_player, self_admin, "kick", null, _stats())
	proof["admin_request_invalid_target"] = invalid.get("outcome") == "invalid_target" and invalid.get("is_local_checked") and invalid_null.get("outcome") == "invalid_target" and self_kick.get("outcome") == "kick"
	var wave := state.source_net_server_admin_request_state(_player(), _other(), "wave", null, _stats())
	proof["admin_request_wave"] = wave.get("ops")[0][0] == "fire_event" and wave.get("ops")[1] == ["skip_wave"] and wave.get("ops")[2][0] == "info" and not wave.get("is_local_checked")
	var ban := state.source_net_server_admin_request_state(_player(), _other(), "ban", null, _stats())
	proof["admin_request_ban"] = ban.get("ops")[1] == ["ban_player_id", "u-bob"] and ban.get("ops")[2] == ["ban_player_ip", "5.6.7.8"] and ban.get("ops")[3][0] == "kick" and ban.get("ops")[3][2] == "banned"
	var no_con := _other()
	no_con["con_present"] = false
	var ban_throws := state.source_net_server_admin_request_state(_player(), no_con, "ban", null, _stats())
	proof["admin_request_ban_no_con_throws"] = ban_throws.get("throws") and ban_throws.get("error") == "NullPointerException" and ban_throws.get("ops").size() == 1
	var trace := state.source_net_server_admin_request_state(_player(), _other(), "trace", null, _stats())
	var trace_local := state.source_net_server_admin_request_state(local_player, _other(), "trace", null, _stats())
	var no_con_player := _player()
	no_con_player["con_present"] = false
	var trace_client := state.source_net_server_admin_request_state(no_con_player, _other(), "trace", null, _stats())
	proof["admin_request_trace"] = trace.get("ops")[1] == ["get_info", "u-bob"] and trace.get("ops")[2][0] == "trace_info_call" and trace.get("ops")[2][3].get("times_joined") == 3 and trace.get("ops")[2][3].get("names") == ["Bob", "Bobby"] and trace_local.get("ops")[2][0] == "trace_info_call" and trace_client.get("ops")[2][0] == "trace_info_client"
	var team := {"is_team": true, "team": "sharded"}
	var switched := state.source_net_server_admin_request_state(_player(), _other(), "switchTeam", team, _stats())
	var not_team := state.source_net_server_admin_request_state(_player(), _other(), "switchTeam", "sharded", _stats())
	proof["admin_request_switch_team"] = switched.get("ops")[1][0] == "team" and switched.get("ops")[1][2] == "sharded" and not_team.get("ops").size() == 1
	var kick := state.source_net_server_admin_request_state(_player(), _other(), "kick", null, _stats())
	proof["admin_request_kick"] = kick.get("ops")[1][0] == "kick" and kick.get("ops")[1][2] == "kick" and kick.get("ops")[2][0] == "info" and not kick.get("throws")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerAdminRequestProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
