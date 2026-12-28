extends RefCounted
class_name SourceGameHeadlessState

const source_runtime_owner_registry := preload("res://src/game/SourceRuntimeOwnerRegistry.gd")
const source_content_registry_runtime_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")

# Vars.headless (Vars.java:208-209):
# `/** whether the game is running on a headless server */`
# `public static boolean headless;`
# -- a static boolean, default false (Java static booleans
# default false). The only assignment in the whole repo is
# ServerLauncher.init() (ServerLauncher.java:45):
# `headless = true;`
# The port derives it from the display server instead
# (decision 2026-11-17 ~12:56, Option 1, the first
# DisplayServer use in the port):
# `DisplayServer.get_name() == "headless"`, stamped onto the
# game node by SourceGameLoopRuntimeState.ready(). The ambient
# gate (N657) already takes this value as its headless_mode
# input (BuildingComp.update, BuildingComp.java:2270-2271):
# `if(!headless && block.ambientSound != Sounds.none && shouldAmbientSound()){`
# `control.sound.loop(block.ambientSound, self(), block.ambientSoundVolume * ambientVolume());`
# This slice only supplies the input, it builds no second gate.
static func source_game_headless_state(game: Object) -> Dictionary:
	var result := {
		"source_owner": source_runtime_owner_registry.PORT_GAME_SOURCE_GAME_HEADLESS_STATE,
		"headless": false,
	}
	if game == null:
		return result
	# bool() has no null overload in GDScript: bool(null) is a
	# parse error when the null is static and a runtime "No
	# constructor" error when the Variant holds null -- so a game
	# without the flag must never reach bool(). The stamped value
	# is always a real bool (ready() stamps the DisplayServer
	# comparison), so comparing with true reads exactly it, and a
	# missing flag reads null, which is not headless like the
	# Java default.
	result["headless"] = game.get("headless") == true
	return result

# Control.forcePlaceAll() (Control.java:301-309, N2750):
# Frame: building descriptor list visited-order;
# delegates sibling placeLandBuild per building and
# sibling configurePlaced once, then clears
# toBePlaced. Before configurePlaced (311).
static func source_control_force_place_all_state(to_be_placed: Array, to_be_placed_configs: Array) -> Dictionary:
	var ops: Array = []
	for build in to_be_placed:
		ops.append_array(source_control_place_land_build_state(build).get("ops"))
	var configured: Dictionary = source_control_configure_placed_state(to_be_placed_configs)
	ops.append_array(configured.get("ops"))
	return {"ops": ops, "to_be_placed_cleared": true, "to_be_placed_configs_cleared": configured.get("cleared")}

# Control.configurePlaced() (Control.java:311-318,
# N2750): Frame: [build, config] descriptor pairs
# visited-order, config identity incl. null;
# configureAny is an op descriptor. Clears
# unconditionally. Before placeLandBuild (320).
static func source_control_configure_placed_state(to_be_placed_configs: Array) -> Dictionary:
	var ops: Array = []
	for pair in to_be_placed_configs:
		ops.append(["configure_any", pair[0], pair[1]])
	return {"ops": ops, "cleared": true}

# Control.placeLandBuild(Building) (Control.java:
# 320-326, N2750): Frame: building descriptor
# {block, team, rotation, x, y, block_size} by
# identity; setBlock supplier () -> build is the
# build itself; dropped/effects are op descriptors.
# Before checkAutoUnlocks (350).
static func source_control_place_land_build_state(build: Dictionary) -> Dictionary:
	return {"ops": [
		["set_block", build.get("block"), build.get("team"), build.get("rotation"), build],
		["dropped", build],
		["core_build_block_effect", build.get("x"), build.get("y"), 0.0, build.get("block")],
		["place_effect", build.get("x"), build.get("y"), build.get("block_size")],
	]}


# Control.loadAsync() (Control.java:329-342, N2813):
# Frame: entity/settings descriptor; scale marker
# width and playerColors[8] rgba precomputed;
# defaults pairs verbatim in Java order, saves
# load last. Before loadSync (345).
static func source_control_load_async_state(scale_marker_width: float, player_color_rgba: int) -> Dictionary:
	var draw_scl := 1.0 / scale_marker_width
	var defaults: Array = [["ip", "localhost"], ["color-0", player_color_rgba], ["name", ""], ["lastBuild", 0]]
	var ops: Array = [["draw_scl", draw_scl], ["set_catch_back", true], ["settings_defaults", defaults], ["saves_load"]]
	return {"ops": ops, "draw_scl": draw_scl, "defaults": defaults}


# Control.loadSync() (Control.java:345-347, N2774):
# single createPlayer() delegate descriptor.
static func source_control_load_sync_state() -> Dictionary:
	return {"ops": [["create_player"]]}


# Control.checkAutoUnlocks() (Control.java:350-358,
# N2750): Frame: net_client is the precomputed
# Net.client() bool (callee body not quoted); node
# descriptors in TechTree.all order, condition
# verbatim with short-circuit objectives leg;
# unlock() delegates the N2747 sibling cross-home.
# Before setInput (385).
static func source_control_check_auto_unlocks_state(net_client: bool, nodes: Array) -> Dictionary:
	if net_client:
		return {"unlocked_names": [], "unlock_results": [], "objectives_evaluated": 0, "visited": 0}
	var unlocked_names: Array = []
	var unlock_results: Array = []
	var objectives_evaluated := 0
	for node in nodes:
		if node.get("content_unlocked") == true:
			continue
		if node.get("has_parent") == true and node.get("parent_unlocked") != true:
			continue
		if int(node.get("requirements_count")) != 0:
			continue
		objectives_evaluated += 1
		var has_incomplete := false
		for complete in node.get("objectives_complete"):
			if complete != true:
				has_incomplete = true
				break
		if has_incomplete:
			continue
		unlocked_names.append(node.get("name"))
		unlock_results.append(source_content_registry_runtime_state.source_unlockable_content_unlock_state(node.get("name"), node.get("unlocked") == true, node.get("always_unlocked") == true))
	return {"unlocked_names": unlocked_names, "unlock_results": unlock_results, "objectives_evaluated": objectives_evaluated, "visited": nodes.size()}

# Control.createPlayer() (Control.java:360-383,
# N2813): Frame: settings values precomputed;
# locale "default" (exact, case-sensitive) swaps
# to the JVM default locale string; input kind by
# mobile flag; player.add only in game; client
# load listener registered unconditionally last.
# Before setInput (385).
static func source_control_create_player_state(player_name: String, locale_setting: String, default_locale: String, color_int: int, mobile: bool, is_game: bool) -> Dictionary:
	var locale := locale_setting
	if locale == "default":
		locale = default_locale
	var input_kind := "MobileInput" if mobile else "DesktopInput"
	var ops: Array = [["player_create"], ["set_name", player_name], ["set_locale", locale], ["color_set", color_int], ["input_new", input_kind]]
	if is_game:
		ops.append(["player_add"])
	ops.append(["events_on_client_load"])
	return {"ops": ops, "player": {"name": player_name, "locale": locale, "color": color_int}, "input_kind": input_kind, "player_added": is_game}

# Control.setInput(InputHandler) (Control.java:
# 385-394, N2750): Frame: processor_present is the
# precomputed contains(old) flag; block carries
# over by identity incl. null; remove unconditional,
# add only when processor_present. Before playMap
# (396).
static func source_control_set_input_state(old_input: Variant, new_input: Variant, block: Variant, processor_present: bool) -> Dictionary:
	var ops: Array = [["remove", old_input]]
	if processor_present:
		ops.append(["add", new_input])
	return {"input": new_input, "block": block, "ops": ops}

# Control.playMap(Map, Rules) (Control.java:396-398, N2737):
# Frame: map/rules descriptors by identity; the
# three-arg callee is a delegate descriptor with
# the hardcoded playtest=false. Before playSector
# (425).
static func source_control_play_map_state(map: Variant, rules: Variant) -> Dictionary:
	return {"delegate": "play_map", "map": map, "rules": rules, "playtest": false}

# Control.playMap(Map, Rules, boolean)
# (Control.java:400-423, N2838): entity/file
# descriptor frame -- settings, invalid flag,
# date string and dialog presence precomputed
# in context; the whole body runs inside the
# loadAnd lambda. Reset, load, rules assign;
# playtesting map only for a playtest; sector
# cleared and editor off always; play; save
# added only when savecreate and not invalid
# and not playtest, named map plus formatted
# date; new-game trigger; invalid playtest
# resumes the editor and fronts the dialog
# when one is present. After playMap delegate
# (396), before playSector single (425).
static func source_control_play_map_playtest_state(map: Variant, rules: Variant, playtest: bool, context: Dictionary) -> Dictionary:
	var ops: Array = [["load_and_begin"], ["logic_reset"], ["world_load_map", map, rules], ["rules_set", rules]]
	var playtesting_map: Variant = null
	if playtest:
		playtesting_map = map
		ops.append(["playtesting_map", map])
	ops.append(["rules_sector", null])
	ops.append(["rules_editor", false])
	ops.append(["logic_play"])
	var save_added: Variant = null
	var guard_evaluated: int = 1
	if context.get("savecreate") == true:
		guard_evaluated += 1
		if context.get("invalid_map") != true:
			guard_evaluated += 1
			if not playtest:
				save_added = str(context.get("map_name")) + " " + str(context.get("date_string"))
				ops.append(["add_save", save_added])
	ops.append(["save_guard_evaluated", guard_evaluated])
	ops.append(["fire_new_game"])
	var resumed: bool = false
	if context.get("invalid_map") == true and playtest:
		resumed = true
		ops.append(["resume_after_playtest", map])
		if context.get("dialog_present") == true:
			ops.append(["dialog_to_front"])
	return {"ops": ops, "playtesting_map": playtesting_map, "sector": null, "editor": false, "save_added": save_added, "resumed": resumed}


# Control.playSector(Sector) (Control.java:425-427,
# N2737): Frame: the sector descriptor is BOTH
# origin and sector of the two-arg callee, same
# object twice. Before playSector (429).
static func source_control_play_sector_single_state(sector: Variant) -> Dictionary:
	return {"delegate": "play_sector", "origin": sector, "sector": sector}

# Control.playSector(Sector, Sector)
# (Control.java:429-431, N2737): Frame:
# origin/sector descriptors by identity, origin
# nullable; fresh WorldReloader flag for the
# three-arg callee. Before playNewSector (565).
static func source_control_play_sector_state(origin: Variant, sector: Variant) -> Dictionary:
	return {"delegate": "play_sector_reloader", "origin": origin, "sector": sector, "reloader_new": true}

# Control.playSector(Sector, Sector,
# WorldReloader) (Control.java:433-563, N2838):
# entity/file descriptor frame -- origin and
# reloader by identity, sector/context dicts
# carry save, preset, clear flags, spawn and
# previous plans/buildings/derelicts with
# precomputed placement validity. Current save
# saved only when present and in game; preset
# quiet-unlock; planet hidden; clearSave is
# planet or campaign clear-on-lose with
# short-circuit; slot branch gated by slot,
# clearSectors and clearSave/hasCore; loaded
# slot with cores plays, without cores either
# fresh sector or the damage-repopulate path
# (default core at spawn, sector damage 1,
# derelict/building/plan carry rules, minimap
# post); spawn tile null returns early and
# skips the final planet hide; a save
# exception clears the sector save, schedules
# the corrupted message, deletes the slot and
# recurses the two-arg overload; otherwise a
# fresh sector. After playSector two-arg
# (429), before playNewSector (565).
static func source_control_play_sector_reloader_state(origin: Variant, sector: Dictionary, reloader: Variant, context: Dictionary) -> Dictionary:
	var ops: Array = [["load_and_begin"]]
	if context.get("current_save_present") == true and context.get("is_game") == true:
		ops.append(["current_save"])
		ops.append(["reset_save"])
	if sector.get("preset_present") == true:
		ops.append(["preset_quiet_unlock"])
	ops.append(["planet_hide"])
	ops.append(["set_last_sector", sector])
	var clear_evaluated: int = 1
	var clear_save: bool = sector.get("planet_clear_on_lose") == true
	if not clear_save:
		clear_evaluated += 1
		clear_save = sector.get("campaign_clear_on_lose") == true
	ops.append(["clear_save_evaluated", clear_evaluated])
	var sector_save: Variant = sector.get("save")
	var branch: String = "play_new_sector"
	var returned_early: bool = false
	var slot_present: bool = sector_save != null
	if slot_present and context.get("clear_sectors") != true and (not clear_save or sector.get("info_has_core") == true):
		if context.get("load_throws") == true:
			branch = "save_exception"
			ops.append(["reloader_begin"])
			ops.append(["slot_load", sector])
			ops.append(["log_err", context.get("error")])
			sector_save = null
			ops.append(["run_task", 10.0, "@save.corrupted"])
			ops.append(["slot_delete"])
			ops.append(["play_sector", origin, sector])
		else:
			var had_no_core: bool = sector.get("info_has_core") != true
			ops.append(["reloader_begin"])
			ops.append(["slot_load", sector])
			ops.append(["slot_set_autosave", true])
			ops.append(["rules_sector", sector])
			ops.append(["cloud_color", sector.get("land_cloud_color")])
			if context.get("cores_empty") == true or had_no_core:
				var spawn_position: int = int(sector.get("spawn_position", 0))
				if clear_save or spawn_position == 0 or sector.get("sector_data_matches") != true:
					branch = "play_new_sector"
					ops.append(["play_new_sector", origin, sector, reloader])
				elif context.get("spawn_tile_present") != true:
					branch = "play_new_sector"
					returned_early = true
					ops.append(["play_new_sector", origin, sector, reloader])
					return {"ops": ops, "clear_save": clear_save, "branch": branch, "sector_save": sector_save, "returned_early": true}
				else:
					branch = "damage_repopulate"
					ops.append(["spawn_set_block", sector.get("default_core"), spawn_position])
					ops.append(["sector_damage_apply", 1.0])
					ops.append(["capture_previous"])
					ops.append(["logic_reset"])
					ops.append(["play_new_sector_full", origin, sector, reloader, spawn_position])
					for generated in context.get("generated_derelicts", []):
						ops.append(["generated_derelict_remove", generated])
					for build in context.get("previous_derelicts", []):
						if build.get("tile_present") == true and build.get("tile_build_present") != true and build.get("valid_place") == true:
							ops.append(["derelict_set_block", build])
					for build in context.get("previous_buildings", []):
						if build.get("power_present") == true:
							ops.append(["power_graph_reset", build])
					for build in context.get("previous_buildings", []):
						if build.get("tile_present") == true and build.get("tile_build_present") != true and build.get("valid_place") == true:
							ops.append(["building_add_plan", build])
							ops.append(["building_set_block", build])
							ops.append(["building_change_team_derelict", build])
							ops.append(["building_dropped", build])
					for build in context.get("previous_buildings", []):
						if build.get("valid") == true:
							ops.append(["building_update_proximity", build])
					for plan in context.get("previous_plans", []):
						var already: bool = plan.get("build_present") == true and plan.get("build_block") == plan.get("block") and int(plan.get("build_tile_x", -1)) == int(plan.get("x", -2)) and int(plan.get("build_tile_y", -1)) == int(plan.get("y", -2)) and plan.get("build_team_is_wave") != true
						if not already:
							ops.append(["plan_carry", plan])
					ops.append(["post_minimap_update_all"])
			else:
				branch = "slot_playing"
				ops.append(["state_playing"])
				ops.append(["reloader_end"])
		ops.append(["planet_hide"])
	else:
		ops.append(["play_new_sector", origin, sector, reloader])
	return {"ops": ops, "clear_save": clear_save, "branch": branch, "sector_save": sector_save, "returned_early": returned_early}


# Control.playNewSector(Sector, Sector,
# WorldReloader) (Control.java:565-567, N2737):
# Frame: descriptors by identity; five-arg callee
# with fresh WorldParams and hardcoded null
# beforePlay. Before isHighScore (589).
static func source_control_play_new_sector_state(origin: Variant, sector: Variant, reloader: Variant) -> Dictionary:
	return {"delegate": "play_new_sector", "origin": origin, "sector": sector, "reloader": reloader, "params_new": true, "before_play": null}

# Control.playNewSector(Sector, Sector,
# WorldReloader, WorldParams, Runnable)
# (Control.java:569-587, N2752): the FULL
# five-arg body behind the N2737 three-arg
# delegate. Frame: origin/sector/reloader/
# params/before_play descriptors by identity
# (origin and before_play nullable);
# WorldReloader is descriptor-only (net
# Tier C, Windows line -- body not ported);
# attempts incremented in GD; ops in exact
# Java order, before_play op only when
# non-null. After playNewSector 3-arg (565),
# before isHighScore (589).
static func source_control_play_new_sector_full_state(origin: Variant, sector: Variant, reloader: Variant, params: Variant, before_play: Variant, attempts: int) -> Dictionary:
	var new_attempts: int = attempts + 1
	var ops: Array = [["reloader_begin"], ["load_sector", sector, params], ["rules_sector", sector], ["info_origin", origin], ["info_destination", origin], ["attempts", new_attempts]]
	if before_play != null:
		ops.append(["before_play"])
	ops.append(["logic_play"])
	ops.append(["save_sector", sector])
	ops.append(["sector_launch_event", sector])
	ops.append(["new_game_trigger"])
	ops.append(["reloader_end"])
	ops.append(["state_playing"])
	return {"ops": ops, "attempts": new_attempts, "origin": origin, "sector": sector, "reloader": reloader}

# Control.isHighScore() (Control.java:589-591, N2610):
#     public boolean isHighScore(){
#         return hiscore;
#     }
# The hiscore field (Control.java:58, `private
# boolean hiscore = false;`) is the precomputed
# frame input. The GD function returns it in a
# one-key envelope. Appended after
# source_game_headless_state (N2300) -- the only
# other function in this file.
static func source_control_is_high_score_state(hiscore: bool) -> Dictionary:
	return {"is_high_score": hiscore}

# Control.dispose() (Control.java:594-611, N2764):
# autosave guard leg-by-leg with short-circuit
# count; flags precomputed (net-client/menu/
# gameOver), save throw skips force_save/info;
# music stops in visited order, net dispose last.
static func source_control_dispose_state(saves_present: bool, current_present: bool, autosave: bool, net_client: bool, is_menu: bool, game_over: bool, save_file: Variant, save_throws: bool, error: Variant, music_tokens: Array) -> Dictionary:
	var legs: Array = [saves_present, current_present, autosave, not net_client, not is_menu, not game_over]
	var evaluated: int = 0
	var guard: bool = true
	for leg in legs:
		evaluated += 1
		if not leg:
			guard = false
			break
	var ops: Array = []
	var saved: bool = false
	if guard:
		ops.append(["save", save_file])
		if save_throws:
			ops.append(["log_err", error])
		else:
			ops.append(["force_save"])
			ops.append(["log_info", "Saved on exit."])
			saved = true
	var stopped: Array = []
	for music in music_tokens:
		stopped.append(music)
		ops.append(["music_stop", music])
	ops.append(["net_dispose"])
	return {"ops": ops, "saved": saved, "guard_evaluated": evaluated, "music_stopped": stopped}

# Control.pause() (Control.java:614-620, N2730):
# Frame: settings/net/state flags precomputed;
# state.set returned as descriptor, event bus
# not ported. After isHighScore (589), before
# resume (623).
static func source_control_pause_state(background_pause: bool, net_active: bool, pause_disabled: bool, state_name: String, was_paused: bool, background_paused: bool) -> Dictionary:
	var result_background := background_paused
	var result_was := was_paused
	var result_state := state_name
	var state_set: Variant = null
	if background_pause and not net_active and not pause_disabled:
		result_background = true
		result_was = state_name == "paused"
		if state_name == "playing":
			result_state = "paused"
			state_set = "paused"
	return {"background_paused": result_background, "was_paused": result_was, "state_name": result_state, "state_set": state_set}

# Control.resume() (Control.java:623-629, N2730):
# Frame: flags precomputed; backgroundPaused
# cleared unconditionally after the guard.
static func source_control_resume_state(state_name: String, was_paused: bool, background_pause: bool, net_active: bool, pause_disabled: bool, background_paused: bool) -> Dictionary:
	var result_state := state_name
	var state_set: Variant = null
	var result_background := background_paused
	if state_name == "paused" and not was_paused and background_pause and not net_active and not pause_disabled:
		result_state = "playing"
		state_set = "playing"
	result_background = false
	return {"state_name": result_state, "state_set": state_set, "background_paused": result_background}

# Control.init() (Control.java:631-666, N2838):
# entity descriptor frame -- the uiscalechanged
# setting and frame delta precomputed. RPC
# update unconditional; the scale dialog only
# when the setting is set, inside a doubly
# nested app post; countdown starts at 660,
# the label decrements by delta first, runs
# the exit runnable at or below zero and still
# formats truncated seconds; exit resets the
# scale to 100, clears the flag, hides and
# exits; cancel button is the exit runnable,
# ok only clears the flag and hides. After
# resume (623), Java order; the generic decl
# line is owned by other slices, not claimed.
static func source_control_init_state(uiscale_changed: bool, delta: float) -> Dictionary:
	var exit_ops: Array = [["settings_put", "uiscale", 100], ["settings_put", "uiscalechanged", false], ["dialog_hide"], ["app_exit"]]
	var ok_ops: Array = [["settings_put", "uiscalechanged", false], ["dialog_hide"]]
	var ops: Array = [["update_rpc"]]
	if not uiscale_changed:
		return {"ops": ops, "dialog_shown": false, "countdown_after": null, "label_seconds": null, "exit_ops": exit_ops, "ok_ops": ok_ops}
	var countdown_after: float = 660.0 - delta
	var label_seconds: int = int(countdown_after / 60.0)
	var dialog_ops: Array = [["dialog_new", "@confirm"], ["dialog_fill_parent", true], ["countdown", 660.0]]
	if countdown_after <= 0.0:
		dialog_ops.append(["exit_run"])
	dialog_ops.append(["label", "uiscale.reset", label_seconds, 10.0])
	dialog_ops.append(["buttons_defaults", 200.0, 60.0])
	dialog_ops.append(["button", "@uiscale.cancel", "exit"])
	dialog_ops.append(["button", "@ok", "ok"])
	dialog_ops.append(["dialog_show"])
	ops.append(["post", ["post", dialog_ops]])
	return {"ops": ops, "dialog_shown": true, "countdown_after": countdown_after, "label_seconds": label_seconds, "exit_ops": exit_ops, "ok_ops": ok_ops}

# Control.update() (Control.java:668-762, N2947):
# descriptor frame -- assets null returns
# before anything; saves then assets update
# with Exception swallowed but Error escaping;
# input state, sound, fullscreen toggle reading
# the setting before graphics then storing;
# NaN player reset with y read only when x is
# clean, unit kill unless dead; NaN camera
# axes reset independently. Game branch: input,
# quadtree, indicators unless paused, rpc timer
# 0/300, core unlock short-circuit, background
# re-pause, cutscene unpause, pause key chain
# short-circuit in Java order, after game over
# forcing paused after the key, menu key chat
# or paused dialog, screenshot unless mobile.
# Menu branch: time unless paused, back chain
# hiding the platform. Every stage throw cuts
# the rest; no outer try finally. After init
# (631), Java order, last Control method.
static func source_control_update_state(assets_present: bool, saves_update_throws: bool, assets_update_throw_kind: String, input_update_state_throws: bool, sound_update_throws: bool, key_fullscreen: bool, settings_fullscreen: bool, settings_get_fullscreen_throws: bool, set_fullscreen_throws: bool, settings_put_fullscreen_throws: bool, player_x: float, player_y: float, player_set_throws: bool, player_dead: bool, player_unit_present: bool, unit_kill_throws: bool, camera_x: float, camera_y: float, unit_width: float, unit_height: float, unit_width_throws: bool, unit_height_throws: bool, state_name: String, input_update_throws: bool, input_update_select_throws: bool, indicators_update_throws: bool, timer_get: bool, timer_get_throws: bool, update_rpc_throws: bool, core_present: bool, core_lookup_throws: bool, net_client: bool, is_campaign: bool, core_items: Array, core_items_each_throw_index: int, background_paused: bool, settings_backgroundpause: bool, settings_get_backgroundpause_throws: bool, net_active: bool, pause_disabled: bool, renderer_cutscene: bool, key_pause: bool, after_game_over: bool, scene_has_dialog: bool, scene_has_keyboard: bool, restart_shown: bool, show_pause_disabled_throws: bool, state_set_throws: bool, key_menu: bool, minimap_shown: bool, chat_shown: bool, chat_hide_throws: bool, paused_shown: bool, paused_show_throws: bool, mobile: bool, key_screenshot: bool, scene_has_field: bool, take_screenshot_throws: bool, time_update_throws: bool, root_children: Array, key_back: bool, platform_hide_throws: bool) -> Dictionary:
	var ops: Array = []
	var evaluated: Array = []
	var result := {"ops": ops, "evaluated": evaluated, "returned_early": false, "assets_exception_ignored": false, "settings_fullscreen": settings_fullscreen, "player_x": player_x, "player_y": player_y, "camera_x": camera_x, "camera_y": camera_y, "state_name": state_name, "unlocked": [], "thrown_error": null, "thrown_stage": null}
	if not assets_present:
		result["returned_early"] = true
		return result
	var stage: Variant = null
	ops.append(["saves_update"])
	if saves_update_throws:
		stage = "saves_update"
	if stage == null:
		ops.append(["assets_update"])
		if assets_update_throw_kind == "exception":
			result["assets_exception_ignored"] = true
		elif assets_update_throw_kind == "error":
			stage = "assets_update"
	if stage == null:
		ops.append(["input_update_state"])
		if input_update_state_throws:
			stage = "input_update_state"
	if stage == null:
		ops.append(["sound_update"])
		if sound_update_throws:
			stage = "sound_update"
	if stage == null and key_fullscreen:
		evaluated.append("fullscreen_setting_read")
		if settings_get_fullscreen_throws:
			stage = "settings_get_fullscreen"
		else:
			ops.append(["set_fullscreen", not settings_fullscreen])
			if set_fullscreen_throws:
				stage = "set_fullscreen"
			else:
				ops.append(["settings_put_fullscreen", not settings_fullscreen])
				if settings_put_fullscreen_throws:
					stage = "settings_put_fullscreen"
				else:
					result["settings_fullscreen"] = not settings_fullscreen
	if stage == null:
		var nan_player := is_nan(player_x)
		if not nan_player:
			evaluated.append("player_y_read")
			nan_player = is_nan(player_y)
		if nan_player:
			ops.append(["player_set", 0.0, 0.0])
			if player_set_throws:
				stage = "player_set"
			else:
				result["player_x"] = 0.0
				result["player_y"] = 0.0
				if not player_dead:
					if not player_unit_present:
						stage = "player_unit"
					else:
						ops.append(["unit_kill"])
						if unit_kill_throws:
							stage = "unit_kill"
	if stage == null and is_nan(camera_x):
		if unit_width_throws:
			stage = "unit_width"
		else:
			result["camera_x"] = unit_width / 2.0
	if stage == null and is_nan(camera_y):
		if unit_height_throws:
			stage = "unit_height"
		else:
			result["camera_y"] = unit_height / 2.0
	if stage == null and state_name != "menu":
		ops.append(["input_update"])
		if input_update_throws:
			stage = "input_update"
		if stage == null:
			ops.append(["input_update_select_quadtree"])
			if input_update_select_throws:
				stage = "input_update_select_quadtree"
		if stage == null and result["state_name"] != "paused":
			ops.append(["indicators_update"])
			if indicators_update_throws:
				stage = "indicators_update"
		if stage == null:
			ops.append(["timer_get", 0, 300])
			if timer_get_throws:
				stage = "timer_get"
			elif timer_get:
				ops.append(["update_rpc"])
				if update_rpc_throws:
					stage = "update_rpc"
		if stage == null:
			ops.append(["core_lookup"])
			if core_lookup_throws:
				stage = "core_lookup"
		if stage == null:
			evaluated.append("unlock_net_client")
			var unlock := not net_client
			if unlock:
				evaluated.append("unlock_core_present")
				unlock = core_present
			if unlock:
				evaluated.append("unlock_is_campaign")
				unlock = is_campaign
			if unlock:
				for i in core_items.size():
					if i == core_items_each_throw_index:
						stage = "core_items_each"
						break
					ops.append(["unlock", core_items[i]])
					result["unlocked"].append(core_items[i])
		if stage == null:
			var repause := background_paused
			evaluated.append("background_paused_read")
			if repause:
				evaluated.append("backgroundpause_setting_read")
				if settings_get_backgroundpause_throws:
					stage = "settings_get_backgroundpause"
					repause = false
				else:
					repause = settings_backgroundpause
			if stage == null and repause:
				evaluated.append("background_net_active")
				repause = not net_active
			if stage == null and repause:
				evaluated.append("background_pause_disabled")
				repause = not pause_disabled
			if stage == null and repause:
				ops.append(["state_set", "paused"])
				if state_set_throws:
					stage = "state_set"
				else:
					result["state_name"] = "paused"
		if stage == null and result["state_name"] == "paused":
			evaluated.append("cutscene_read")
			if renderer_cutscene:
				ops.append(["state_set", "playing"])
				if state_set_throws:
					stage = "state_set"
				else:
					result["state_name"] = "playing"
		if stage == null:
			evaluated.append("pause_net_client")
			var pause_key := not net_client
			if pause_key:
				evaluated.append("pause_key")
				pause_key = key_pause
			if pause_key:
				evaluated.append("pause_is_campaign")
				var over := is_campaign
				if over:
					evaluated.append("pause_after_game_over")
					over = after_game_over
				pause_key = not over
			if pause_key:
				evaluated.append("pause_cutscene")
				pause_key = not renderer_cutscene
			if pause_key:
				evaluated.append("pause_has_dialog")
				pause_key = not scene_has_dialog
			if pause_key:
				evaluated.append("pause_has_keyboard")
				pause_key = not scene_has_keyboard
			if pause_key:
				evaluated.append("pause_restart_shown")
				pause_key = not restart_shown
			if pause_key:
				evaluated.append("pause_state_paused")
				var in_state: bool = result["state_name"] == "paused"
				if not in_state:
					evaluated.append("pause_state_playing")
					in_state = result["state_name"] == "playing"
				pause_key = in_state
			if pause_key:
				if pause_disabled:
					ops.append(["show_pause_disabled"])
					if show_pause_disabled_throws:
						stage = "show_pause_disabled"
				else:
					var target := "playing" if result["state_name"] == "paused" else "paused"
					ops.append(["state_set", target])
					if state_set_throws:
						stage = "state_set"
					else:
						result["state_name"] = target
		if stage == null:
			evaluated.append("over_is_campaign")
			var force_pause := is_campaign
			if force_pause:
				evaluated.append("over_after_game_over")
				force_pause = after_game_over
			if force_pause:
				ops.append(["state_set", "paused"])
				if state_set_throws:
					stage = "state_set"
				else:
					result["state_name"] = "paused"
		if stage == null:
			evaluated.append("menu_key")
			var menu_key := key_menu
			if menu_key:
				evaluated.append("menu_restart_shown")
				menu_key = not restart_shown
			if menu_key:
				evaluated.append("menu_minimap_shown")
				menu_key = not minimap_shown
			if menu_key:
				evaluated.append("menu_chat_shown")
				if chat_shown:
					ops.append(["chat_hide"])
					if chat_hide_throws:
						stage = "chat_hide"
				else:
					evaluated.append("menu_paused_shown")
					var show_paused := not paused_shown
					if show_paused:
						evaluated.append("menu_has_dialog")
						show_paused = not scene_has_dialog
					if show_paused:
						ops.append(["paused_show"])
						if paused_show_throws:
							stage = "paused_show"
						else:
							evaluated.append("menu_net_active")
							var menu_pause := not net_active
							if menu_pause:
								evaluated.append("menu_pause_disabled")
								menu_pause = not pause_disabled
							if menu_pause:
								ops.append(["state_set", "paused"])
								if state_set_throws:
									stage = "state_set"
								else:
									result["state_name"] = "paused"
		if stage == null:
			evaluated.append("screenshot_mobile")
			var shot := not mobile
			if shot:
				evaluated.append("screenshot_key")
				shot = key_screenshot
			if shot:
				evaluated.append("screenshot_has_field")
				shot = not scene_has_field
			if shot:
				evaluated.append("screenshot_has_keyboard")
				shot = not scene_has_keyboard
			if shot:
				ops.append(["take_map_screenshot"])
				if take_screenshot_throws:
					stage = "take_map_screenshot"
	elif stage == null:
		if state_name != "paused":
			ops.append(["time_update"])
			if time_update_throws:
				stage = "time_update"
		if stage == null:
			evaluated.append("back_has_dialog")
			var back := not scene_has_dialog
			if back:
				evaluated.append("back_root_empty")
				back = not root_children.is_empty()
			if back:
				evaluated.append("back_peek_dialog")
				back = root_children[root_children.size() - 1] != "dialog"
			if back:
				evaluated.append("back_key")
				back = key_back
			if back:
				ops.append(["platform_hide"])
				if platform_hide_throws:
					stage = "platform_hide"
	if stage != null:
		result["thrown_error"] = str(stage) + "_throw"
		result["thrown_stage"] = stage
	return result
