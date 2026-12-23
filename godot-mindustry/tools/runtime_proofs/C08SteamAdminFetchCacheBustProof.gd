extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var url0 := "https://raw.example/master/data.json"
	var off := state.source_steam_admin_fetch_cache_bust_state(false, true, "https://api.example", url0, "abc123", null, null)
	proof["not_steam_noop"] = off.get("ops") == [] and off.get("callback_ops") == [] and off.get("fetched_url") == null and off.get("error") == null
	var plain := state.source_steam_admin_fetch_cache_bust_state(true, false, "https://api.example", url0, null, null, null)
	proof["plain_fetch_impl_url0"] = plain.get("ops") == [["fetch_impl", url0]] and plain.get("callback_ops") == [] and plain.get("fetched_url") == url0 and plain.get("error") == null
	var plain_err := state.source_steam_admin_fetch_cache_bust_state(true, false, "https://api.example", url0, null, null, "impl_err")
	proof["plain_impl_error_propagates"] = plain_err.get("error") == "impl_err" and plain_err.get("ops") == [["fetch_impl", url0]]
	var bust := state.source_steam_admin_fetch_cache_bust_state(true, true, "https://api.example", url0, "abc123", null, null)
	proof["cache_bust_http_url"] = bust.get("ops") == [["http_get", "https://api.example/repos/Anuken/MindustrySteamBans/commits?path=data.json&per_page=1"], ["http_submit"]] and bust.get("callback_ops") == [["fetch_impl", "https://raw.example/abc123/data.json"]]
	var twice := state.source_steam_admin_fetch_cache_bust_state(true, true, "https://api.example", "https://master.example/master/data.json", "sha9", null, null)
	proof["sha_replaces_master_all"] = twice.get("fetched_url") == "https://sha9.example/sha9/data.json"
	var empty_sha := state.source_steam_admin_fetch_cache_bust_state(true, true, "https://api.example", url0, "", null, null)
	proof["sha_empty_removes_master"] = empty_sha.get("fetched_url") == "https://raw.example//data.json"
	var parse_fail := state.source_steam_admin_fetch_cache_bust_state(true, true, "https://api.example", url0, null, "parse_err", null)
	proof["parse_fail_fallback"] = parse_fail.get("callback_ops") == [["log_err", "Failed to fetch latest commit", "parse_err"], ["fetch_impl", url0]] and parse_fail.get("fetched_url") == url0 and parse_fail.get("error") == null
	var impl_throw := state.source_steam_admin_fetch_cache_bust_state(true, true, "https://api.example", url0, "abc123", null, "impl_err")
	proof["impl_throw_in_try_fallback"] = impl_throw.get("callback_ops") == [["fetch_impl", "https://raw.example/abc123/data.json"], ["log_err", "Failed to fetch latest commit", "impl_err"], ["fetch_impl", url0]] and impl_throw.get("fetched_url") == url0 and impl_throw.get("error") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_STEAM_ADMIN_FETCH_CACHE_BUST_PROOF " + JSON.stringify(proof))
	get_tree().quit()
