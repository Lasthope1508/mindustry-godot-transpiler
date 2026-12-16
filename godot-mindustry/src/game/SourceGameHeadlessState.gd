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
