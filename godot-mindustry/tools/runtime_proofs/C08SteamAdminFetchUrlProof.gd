extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var err := state.source_steam_admin_fetch_url_state("https://gh.example/data.json", "fail_cb", "error", "http_err", "", false, false, [], [], null, ["steam:a"], ["old_ban"], ["old_admin"])
	proof["http_chain_order"] = err.get("ops").slice(0, 3) == [["http_get", "https://gh.example/data.json"], ["http_error_handler"], ["http_submit"]]
	proof["error_leg_log_and_fail"] = err.get("ops").slice(3) == [["log_err", "Failed to fetch Steam bans", "http_err"], ["fail_run", "fail_cb"]] and err.get("callback_ops") == []
	proof["error_keeps_old_data"] = err.get("bans") == ["old_ban"] and err.get("admins") == ["old_admin"] and err.get("kicked") == []
	var ok := state.source_steam_admin_fetch_url_state("https://gh.example/data.json", "fail_cb", "submit", null, "{\"bans\":[]}", true, false, ["steam:c", "steam:a"], ["steam:root"], null, ["steam:a", "steam:b", "steam:c"], ["old_ban"], ["old_admin"])
	proof["submit_posts_and_parses"] = ok.get("ops").back() == ["core_app_post"] and ok.get("callback_ops")[0] == ["json_read", "SteamAdminData", "{\"bans\":[]}"]
	proof["parse_replaces_data"] = ok.get("bans") == ["steam:c", "steam:a"] and ok.get("admins") == ["steam:root"]
	proof["kicks_banned_online_in_order"] = ok.get("kicked") == ["steam:a", "steam:c"] and ok.get("callback_ops").slice(1) == [["kick", "steam:a", "banned"], ["kick", "steam:c", "banned"]]
	var bad := state.source_steam_admin_fetch_url_state("https://gh.example/data.json", "fail_cb", "submit", null, "not json", false, false, [], [], "parse_err", ["steam:a"], ["old_ban"], ["old_admin"])
	proof["parse_fail_keeps_old_and_logs"] = bad.get("bans") == ["old_ban"] and bad.get("admins") == ["old_admin"] and bad.get("kicked") == [] and bad.get("callback_ops").back() == ["log_err", "Failed to parse Steam ban data", "parse_err"]
	var null_data := state.source_steam_admin_fetch_url_state("https://gh.example/data.json", "fail_cb", "submit", null, "null", true, true, [], [], "npe_err", ["steam:a"], ["old_ban"], ["old_admin"])
	proof["parsed_null_data_null_and_logs"] = null_data.get("bans") == null and null_data.get("admins") == null and null_data.get("kicked") == [] and null_data.get("callback_ops").back() == ["log_err", "Failed to parse Steam ban data", "npe_err"]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_STEAM_ADMIN_FETCH_URL_PROOF " + JSON.stringify(proof))
	get_tree().quit()
