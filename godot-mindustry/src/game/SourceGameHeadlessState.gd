extends RefCounted
class_name SourceGameHeadlessState

const source_runtime_owner_registry := preload("res://src/game/SourceRuntimeOwnerRegistry.gd")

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
