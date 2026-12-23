extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var first := state.source_steam_admin_fetch_impl_state("https://gh.example/abc/data.json", "https://mirror.example/data.json", false, null)
	proof["fetch_first_with_fail_chain"] = first.get("ops")[0] == ["fetch", "https://gh.example/abc/data.json", ["fetch", "https://mirror.example/data.json", ["noop"]]]
	proof["timer_scheduled_300_both"] = first.get("ops").size() == 2 and first.get("ops")[1][0] == "timer_schedule" and first.get("ops")[1][1] == "SteamAdmin::fetch" and first.get("ops")[1][2] == 300.0 and first.get("ops")[1][3] == 300.0
	var again := state.source_steam_admin_fetch_impl_state("https://gh.example/abc/data.json", "https://mirror.example/data.json", true, null)
	proof["already_scheduled_no_timer"] = again.get("ops").size() == 1 and again.get("scheduled") == true and again.get("error") == null
	var failed := state.source_steam_admin_fetch_impl_state("https://gh.example/abc/data.json", "https://mirror.example/data.json", false, "fetch_err")
	proof["fetch_error_no_schedule"] = failed.get("ops").size() == 1 and failed.get("scheduled") == false and failed.get("error") == "fetch_err"
	var failed_scheduled := state.source_steam_admin_fetch_impl_state("https://gh.example/abc/data.json", "https://mirror.example/data.json", true, "fetch_err")
	proof["fetch_error_keeps_scheduled"] = failed_scheduled.get("ops").size() == 1 and failed_scheduled.get("scheduled") == true and failed_scheduled.get("error") == "fetch_err"
	var verbatim := state.source_steam_admin_fetch_impl_state("weird url with spaces?x=1&y=2", "mirror2", true, null)
	proof["github_url_verbatim"] = verbatim.get("ops")[0][1] == "weird url with spaces?x=1&y=2" and verbatim.get("ops")[0][2][1] == "mirror2"
	proof["timer_after_fetch_order"] = first.get("ops")[0][0] == "fetch" and first.get("ops")[1][0] == "timer_schedule"
	proof["scheduled_flag_set_true"] = first.get("scheduled") == true and first.get("error") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_STEAM_ADMIN_FETCH_IMPL_PROOF " + JSON.stringify(proof))
	get_tree().quit()
