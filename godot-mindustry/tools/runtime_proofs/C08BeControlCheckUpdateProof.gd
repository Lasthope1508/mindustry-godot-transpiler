extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var url := "https://api.github.com/repos/Anuken/MindustryBuilds/releases/latest"
	var assets: Array = [{"name": "Mindustry-BE-Server.jar", "browser_download_url": "srv"}, {"name": "Mindustry-BE-Desktop.jar", "browser_download_url": "desk"}, {"name": "Mindustry-BE-Desktop-2.jar", "browser_download_url": "desk2"}]
	var r1 := state.source_be_control_check_update_state("error", "UnknownHostException", "", null, true, null, 100, false, null, true, 99, "old", null, true, null)
	proof["error_leg_done_false_no_post_no_log"] = r1.get("ops") == [["http_get", url], ["done", false]] and r1.get("done_called") == true and r1.get("done_value") == false and r1.get("done_via") == "error_callback" and r1.get("post_scheduled") == false and r1.get("show_dialog_called") == false and r1.get("error") == null and r1.get("http_error") == "UnknownHostException" and r1.get("new_build") == null and r1.get("update_available") == true and r1.get("update_build") == 99 and r1.get("update_url") == "old"
	var r2 := state.source_be_control_check_update_state("submit", null, "{}", null, true, "250", 100, false, assets, false, 0, null, null, true, null)
	var r2b := state.source_be_control_check_update_state("submit", null, "{}", null, true, "250", 100, true, assets, false, 0, null, null, true, null)
	proof["newer_build_assigns_then_dialog_done_true"] = r2.get("asset_prefix") == "Mindustry-BE-Desktop" and r2.get("matched_asset_name") == "Mindustry-BE-Desktop.jar" and r2.get("update_available") == true and r2.get("update_build") == 250 and r2.get("update_url") == "desk" and r2.get("ops") == [["http_get", url], ["jval_read", "{}"], ["core_app_post"], ["show_update_dialog"], ["done", true]] and r2.get("done_via") == "post" and r2.get("error") == null and r2b.get("asset_prefix") == "Mindustry-BE-Server" and r2b.get("matched_asset_name") == "Mindustry-BE-Server.jar" and r2b.get("update_url") == "srv"
	var r3 := state.source_be_control_check_update_state("submit", null, "{}", null, true, "100", 100, false, null, true, 99, "old", null, true, null)
	proof["not_newer_post_done_false_stale_kept"] = r3.get("new_build") == 100 and r3.get("asset_prefix") == null and r3.get("ops") == [["http_get", url], ["jval_read", "{}"], ["core_app_post"], ["done", false]] and r3.get("done_value") == false and r3.get("done_via") == "post" and r3.get("error") == null and r3.get("update_available") == true and r3.get("update_build") == 99 and r3.get("update_url") == "old"
	var r4 := state.source_be_control_check_update_state("submit", null, "{}", null, true, null, 0, false, null, false, 0, null, null, true, null)
	var r4b := state.source_be_control_check_update_state("submit", null, "{}", null, true, "abc", 100, false, null, false, 0, null, null, true, null)
	var r4c := state.source_be_control_check_update_state("submit", null, "{}", null, true, "+12", 100, false, null, false, 0, null, null, true, null)
	var r4d := state.source_be_control_check_update_state("submit", null, "{}", null, true, " 12", 100, false, null, false, 0, null, null, true, null)
	var r4e := state.source_be_control_check_update_state("submit", null, "{}", null, true, "9999999999", 100, false, null, false, 0, null, null, true, null)
	var r4f := state.source_be_control_check_update_state("submit", null, "{}", null, true, 300, 100, false, assets, false, 0, null, null, true, null)
	proof["tag_default_and_parse_int_min_value"] = r4.get("tag_string") == "0" and r4.get("new_build") == 0 and r4.get("done_value") == false and r4b.get("new_build") == -2147483648 and r4b.get("error") == null and r4b.get("done_value") == false and r4b.get("done_via") == "post" and r4c.get("new_build") == 12 and r4d.get("new_build") == -2147483648 and r4e.get("new_build") == -2147483648 and r4f.get("tag_string") == "300" and r4f.get("new_build") == 300 and r4f.get("done_value") == true
	var r5 := state.source_be_control_check_update_state("submit", null, "{}", null, true, "250", 100, false, [], false, 0, null, null, true, null)
	var r5b := state.source_be_control_check_update_state("submit", null, "{}", null, true, "250", 100, false, null, false, 0, null, null, true, null)
	var r5c := state.source_be_control_check_update_state("submit", null, "{}", null, true, "250", 100, false, "not_array", false, 0, null, null, true, null)
	var r5d := state.source_be_control_check_update_state("submit", null, "{}", null, true, "250", 100, false, [{"name": "Other.jar", "browser_download_url": "x"}], false, 0, null, null, true, null)
	proof["asset_missing_or_assets_null_npe_done_never"] = r5.get("error") == "NullPointerException" and r5.get("done_called") == false and r5.get("post_scheduled") == false and r5.get("asset_prefix") == "Mindustry-BE-Desktop" and r5.get("matched_asset_name") == null and r5.get("update_available") == false and r5b.get("error") == "NullPointerException" and r5b.get("done_called") == false and r5c.get("error") == "UnsupportedOperationException" and r5c.get("done_called") == false and r5d.get("error") == "NullPointerException" and r5d.get("done_called") == false and r5d.get("update_build") == 0
	var r6 := state.source_be_control_check_update_state("submit", null, "not json", "JsonException", true, "250", 100, false, assets, false, 0, null, null, true, null)
	var r6b := state.source_be_control_check_update_state("submit", null, "[]", null, false, "250", 100, false, assets, false, 0, null, null, true, null)
	var r6c := state.source_be_control_check_update_state("submit", null, "{}", null, true, true, 100, false, assets, false, 0, null, null, true, null)
	var r6d := state.source_be_control_check_update_state("submit", null, "{}", null, true, "250", 100, false, ["junk", {"name": "Mindustry-BE-Desktop.jar", "browser_download_url": "desk"}], false, 0, null, null, true, null)
	var r6e := state.source_be_control_check_update_state("submit", null, "{}", null, true, "250", 100, false, [{"name": true, "browser_download_url": "desk"}], false, 0, null, null, true, null)
	var r6f := state.source_be_control_check_update_state("submit", null, "{}", null, true, "250", 100, false, [{"name": "Mindustry-BE-Desktop.jar", "browser_download_url": true}], false, 0, null, null, true, null)
	proof["parse_and_shape_throws_done_never"] = r6.get("error") == "JsonException" and r6.get("ops") == [["http_get", url], ["jval_read", "not json"]] and r6.get("done_called") == false and r6b.get("error") == "UnsupportedOperationException" and r6b.get("done_called") == false and r6c.get("error") == "UnsupportedOperationException" and r6c.get("tag_string") == null and r6c.get("new_build") == null and r6d.get("error") == "UnsupportedOperationException" and r6d.get("done_called") == false and r6e.get("error") == "UnsupportedOperationException" and r6f.get("error") == "UnsupportedOperationException" and r6f.get("update_available") == false and r6f.get("done_called") == false
	var r7 := state.source_be_control_check_update_state("submit", null, "{}", null, true, "250", 100, false, assets, false, 0, null, "RuntimeException", true, null)
	var r7b := state.source_be_control_check_update_state("submit", null, "{}", null, true, "250", 100, false, assets, false, 0, null, null, false, null)
	proof["dialog_throw_after_assign_done_not_called"] = r7.get("update_available") == true and r7.get("update_build") == 250 and r7.get("update_url") == "desk" and r7.get("post_scheduled") == true and r7.get("show_dialog_called") == true and r7.get("done_called") == false and r7.get("error") == "RuntimeException" and r7.get("ops") == [["http_get", url], ["jval_read", "{}"], ["core_app_post"], ["show_update_dialog"]] and r7b.get("error") == "NullPointerException" and r7b.get("done_called") == false and r7b.get("update_build") == 250
	var r8 := state.source_be_control_check_update_state("submit", null, "{}", null, true, "250", 100, false, [{"name": "Mindustry-BE-Desktop.jar", "browser_download_url": null}], false, 0, null, null, true, null)
	var r8b := state.source_be_control_check_update_state("submit", null, "{}", null, true, "50", 100, false, null, false, 0, null, null, true, "RuntimeException")
	var r8c := state.source_be_control_check_update_state("error", "ConnectException", "", null, true, null, 100, false, null, false, 0, null, null, false, null)
	proof["url_default_and_done_throw"] = r8.get("update_url") == "" and r8.get("done_value") == true and r8.get("error") == null and r8b.get("done_called") == true and r8b.get("done_value") == false and r8b.get("error") == "RuntimeException" and r8c.get("error") == "NullPointerException" and r8c.get("done_called") == false and r8c.get("ops") == [["http_get", url]] and r8c.get("http_error") == "ConnectException"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_BE_CONTROL_CHECK_UPDATE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
