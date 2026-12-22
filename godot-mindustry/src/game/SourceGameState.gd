extends RefCounted
class_name SourceGameState


# Difficulty/Gamemode/AttackIndicators family (N2634, batch C8-31
# SLOT-A16 -- Tier A). Seven accessors of
# mindustry.game.Difficulty (Difficulty.java),
# mindustry.game.Gamemode (Gamemode.java) and
# mindustry.game.AttackIndicators (AttackIndicators.java):
# localized (32), percentStat (36), percentStatNeg (40),
# valid (74), description (78), toString (83), list (16).
# All inputs are precomputed frame values -- no live
# game object is read. Function order follows
# the draft order within the family.
# (N2646, batch C8-34 SLOT-B13 -- Tier B, adds
# Difficulty.info (23) ahead of localized (32),
# in Java order.)


# CampaignRules.apply(Planet, Rules) (CampaignRules.java:18-43,
# N2697, batch C8-44 SLOT-C1 -- Tier C):
# Frame: campaign Dictionary carries the CampaignRules fields
# plus the three precomputed Difficulty multipliers; rules
# Dictionary is mutated in place; wave_team_rules Dictionary
# is the precomputed rules.teams.get(rules.waveTeam) entry
# (Team.rules() is twin-pending and is NOT called);
# planet_show_rts_ai_rule and is_game are precomputed bools;
# units is an Array of {team, is_player} descriptors and the
# resetController branch returns the matching unit indexes
# instead of touching live Groups. sectorInvasion,
# legacyLaunchPads and clearSectorOnLose are never applied
# by the Java body and stay untouched. Float fields are
# float32, as in Java.
static func _campaign_rules_float32(value: float) -> float:
	var buf := PackedByteArray()
	buf.resize(4)
	buf.encode_float(0, value)
	return buf.decode_float(0)


static func source_campaign_rules_apply_state(campaign: Dictionary, rules: Dictionary, wave_team_rules: Dictionary, planet_show_rts_ai_rule: bool, is_game: bool, units: Array) -> Dictionary:
	rules["static_fog"] = campaign.get("fog", false)
	rules["fog"] = campaign.get("fog", false)
	rules["hide_spawns"] = campaign.get("hide_spawns", false)
	rules["random_wave_ai"] = campaign.get("random_wave_ai", false)
	rules["pause_disabled"] = campaign.get("pause_disabled", false)
	rules["objective_timer_multiplier"] = _campaign_rules_float32(campaign.get("difficulty_wave_time_multiplier", 1.0))
	var reset_unit_indexes: Array = []
	if planet_show_rts_ai_rule:
		var enabled: bool = campaign.get("rts_ai", false) and rules.get("attack_mode", false)
		var swapped: bool = wave_team_rules.get("rts_ai", false) != enabled
		wave_team_rules["rts_ai"] = enabled
		wave_team_rules["rts_max_squad"] = 15
		if swapped and is_game:
			for i in units.size():
				var unit: Dictionary = units[i]
				if unit.get("team") == rules.get("wave_team") and not unit.get("is_player", false):
					reset_unit_indexes.append(i)
	wave_team_rules["block_health_multiplier"] = _campaign_rules_float32(campaign.get("difficulty_enemy_health_multiplier", 1.0))
	wave_team_rules["unit_health_multiplier"] = _campaign_rules_float32(campaign.get("difficulty_enemy_health_multiplier", 1.0))
	wave_team_rules["unit_cost_multiplier"] = _campaign_rules_float32(1.0 / _campaign_rules_float32(campaign.get("difficulty_enemy_spawn_multiplier", 1.0)))
	wave_team_rules["unit_build_speed_multiplier"] = _campaign_rules_float32(campaign.get("difficulty_enemy_spawn_multiplier", 1.0))
	return {"rules": rules, "wave_team_rules": wave_team_rules, "reset_unit_indexes": reset_unit_indexes}


# Difficulty.info() (Difficulty.java:23-30):
#     public String info(){
#         String res =
#         (enemyHealthMultiplier == 1f ? "" : Core.bundle.format("difficulty.enemyHealthMultiplier", percentStat(enemyHealthMultiplier)) + "\n") +
#         (enemySpawnMultiplier == 1f ? "" : Core.bundle.format("difficulty.enemySpawnMultiplier", percentStat(enemySpawnMultiplier)) + "\n") +
#         (waveTimeMultiplier == 1f ? "" : Core.bundle.format("difficulty.waveTimeMultiplier", percentStatNeg(waveTimeMultiplier)) + "\n");
#
#         return res.isEmpty() ? Core.bundle.get("difficulty.nomodifiers") : res;
# Frame: The frame hands the three multipliers plus the precomputed bundle.format line texts (one per multiplier) and the precomputed "difficulty.nomodifiers" text; GD includes a line only when its multiplier differs from 1.0, appends a trailing newline per line, and falls back to the nomodifiers text when no line applies.
static func source_difficulty_info_state(enemy_health_multiplier: float, enemy_spawn_multiplier: float, wave_time_multiplier: float, health_line: String, spawn_line: String, wave_line: String, nomodifiers_text: String) -> Dictionary:
	var res := ""
	if enemy_health_multiplier != 1.0:
		res += health_line + "\n"
	if enemy_spawn_multiplier != 1.0:
		res += spawn_line + "\n"
	if wave_time_multiplier != 1.0:
		res += wave_line + "\n"
	return {"info": res if not res.is_empty() else nomodifiers_text}


# Difficulty.localized() (Difficulty.java:32-34):
#     public String localized(){
#         return Core.bundle.get("difficulty." + name());
# Frame: Bundle lookup is precomputed; the frame hands the localized string.
static func source_difficulty_localized_state(difficulty_name: String, localized: String) -> Dictionary:
	return {"localized": localized}


# Difficulty.percentStat(float) (Difficulty.java:36-38):
#     static String percentStat(float val){
#         return ((int)(val * 100 - 100) > 0 ? "[negstat]+" : "[stat]") + (int)(val * 100 - 100) + "%[]";
# Frame: Java (int) truncates toward zero; GD int() does the same.
static func source_difficulty_percent_stat_state(val: float) -> Dictionary:
	return {"stat": ("[negstat]+" if int(val * 100 - 100) > 0 else "[stat]") + str(int(val * 100 - 100)) + "%[]"}


# Difficulty.percentStatNeg(float) (Difficulty.java:40-42):
#     static String percentStatNeg(float val){
#         return ((int)(val * 100 - 100) > 0 ? "[stat]+" : "[negstat]") + (int)(val * 100 - 100) + "%[]";
# Frame: Java (int) truncates toward zero; GD int() does the same.
static func source_difficulty_percent_stat_neg_state(val: float) -> Dictionary:
	return {"stat": ("[stat]+" if int(val * 100 - 100) > 0 else "[negstat]") + str(int(val * 100 - 100)) + "%[]"}


# Gamemode.apply(Rules) (Gamemode.java:68-71, N2697, batch
# C8-44 SLOT-C1 -- Tier C): runs the enum preset lambda
# (Gamemode.java:10-41) on the rules and returns the same
# object.
# Frame: mode_name selects the preset; rules Dictionary is
# mutated in place and returned by identity; wave_team_rules
# Dictionary is the precomputed waveTeam.rules() entry for
# the attack preset (Team.rules() is twin-pending and is
# NOT called). Time.toMinutes is the arc constant
# 60f * 60f, so attack waveSpacing is 7200f.
static func source_gamemode_apply_state(mode_name: String, rules: Dictionary, wave_team_rules: Dictionary) -> Dictionary:
	match mode_name:
		"survival":
			rules["wave_timer"] = true
			rules["waves"] = true
		"sandbox":
			rules["infinite_resources"] = true
			rules["allow_edit_rules"] = true
			rules["waves"] = true
			rules["wave_timer"] = false
		"attack":
			rules["attack_mode"] = true
			rules["wave_timer"] = true
			rules["wave_spacing"] = 7200.0
			wave_team_rules["infinite_resources"] = true
		"pvp":
			rules["pvp"] = true
			rules["enemy_core_build_radius"] = 600.0
			rules["build_cost_multiplier"] = 1.0
			rules["build_speed_multiplier"] = 1.0
			rules["unit_build_speed_multiplier"] = 2.0
			rules["attack_mode"] = true
		"editor":
			rules["infinite_resources"] = true
			rules["instant_build"] = true
			rules["editor"] = true
			rules["waves"] = false
			rules["wave_timer"] = false
	return {"rules": rules, "wave_team_rules": wave_team_rules}


# Gamemode.valid(Map) (Gamemode.java:74-76):
#     public boolean valid(Map map){
#         return validator.get(map);
# Frame: The validator is resolved by the frame; GD only echoes the precomputed bool.
static func source_gamemode_valid_state(valid: bool) -> Dictionary:
	return {"valid": valid}


# Gamemode.description() (Gamemode.java:78-80):
#     public String description(){
#         return Core.bundle.get("mode." + name() + ".description");
# Frame: Bundle lookup is precomputed; the frame hands the description string.
static func source_gamemode_description_state(mode_name: String, description: String) -> Dictionary:
	return {"description": description}


# Gamemode.toString() (Gamemode.java:83-85):
#     public String toString(){
#         return Core.bundle.get("mode." + name() + ".name");
# Frame: Bundle lookup is precomputed; the frame hands the display name.
static func source_gamemode_to_string_state(mode_name: String, display_name: String) -> Dictionary:
	return {"to_string": display_name}


# AttackIndicators.list() (AttackIndicators.java:16-18):
#     public LongSeq list(){
#         return indicators;
# Frame: LongSeq maps to Array of int; the frame hands a snapshot Array.
static func source_attack_indicators_list_state(indicators: Array) -> Dictionary:
	return {"indicators": indicators}


# AttackIndicators packed-long helpers: the generated
# Indicator struct packs pos (int) in the low 32 bits and
# time (float bits) in the high 32 bits. Point2.pack casts
# both coordinates to shorts: x in the high 16 bits of pos,
# y in the low 16 bits.
static func _attack_indicator_pos(l: int) -> int:
	var p: int = l & 0xFFFFFFFF
	return p - 0x100000000 if p >= 0x80000000 else p


static func _attack_indicator_time(l: int) -> float:
	var buf := PackedByteArray()
	buf.resize(4)
	buf.encode_u32(0, (l >> 32) & 0xFFFFFFFF)
	return buf.decode_float(0)


static func _attack_indicator_with_time(l: int, time: float) -> int:
	var buf := PackedByteArray()
	buf.resize(4)
	buf.encode_float(0, time)
	return (l & 0xFFFFFFFF) | (buf.decode_s32(0) << 32)


static func _attack_indicator_pack(pos: int, time: float) -> int:
	return _attack_indicator_with_time(pos & 0xFFFFFFFF, time)


static func _attack_indicator_point_pack(x: int, y: int) -> int:
	var sx: int = x & 0xFFFF
	if sx >= 0x8000:
		sx -= 0x10000
	return (sx << 16) | (y & 0xFFFF)


# AttackIndicators.clear() (AttackIndicators.java:20-23):
# Frame: indicators Array of packed longs, pos_to_index
# Dictionary pos -> index. Both cleared in place.
static func source_attack_indicators_clear_state(indicators: Array, pos_to_index: Dictionary) -> Dictionary:
	indicators.clear()
	pos_to_index.clear()
	return {"indicators": indicators, "pos_to_index": pos_to_index}


# AttackIndicators.add(int, int) (AttackIndicators.java:25-37):
# Frame: same indicators/pos_to_index frame as clear above.
# An existing pos only resets its time to 0; a stale index
# at or past the end writes the backing slot in Java and
# has no observable effect on the frame, so it is a no-op.
static func source_attack_indicators_add_state(x: int, y: int, indicators: Array, pos_to_index: Dictionary) -> Dictionary:
	var pos: int = _attack_indicator_point_pack(x, y)
	var index: int = pos_to_index.get(pos, -1)
	if index != -1:
		if index >= 0 and index < indicators.size():
			indicators[index] = _attack_indicator_with_time(indicators[index], 0.0)
	else:
		indicators.append(_attack_indicator_pack(pos, 0.0))
		pos_to_index[pos] = indicators.size() - 1
	return {"indicators": indicators, "pos_to_index": pos_to_index}


# AttackIndicators.update() (AttackIndicators.java:40-54):
# Frame: same indicators/pos_to_index frame, delta is the
# precomputed Time.delta, duration is 900 (15f * 60f).
# Time addition is float32. Removal swaps the last element
# into the hole (LongSeq is unordered) and reprocesses it;
# when the removed element was last, the stale backing slot
# still holds it, so its pos is re-registered at the old
# index (bug-faithful).
static func source_attack_indicators_update_state(indicators: Array, pos_to_index: Dictionary, delta: float) -> Dictionary:
	var i: int = 0
	while i < indicators.size():
		var l: int = indicators[i]
		var buf := PackedByteArray()
		buf.resize(4)
		buf.encode_float(0, _attack_indicator_time(l) + delta)
		l = _attack_indicator_with_time(l, buf.decode_float(0))
		indicators[i] = l
		if _attack_indicator_time(l) >= 900.0:
			var removed_pos: int = _attack_indicator_pos(l)
			indicators[i] = indicators[indicators.size() - 1]
			indicators.pop_back()
			pos_to_index.erase(removed_pos)
			if indicators.size() > 0:
				var relocated_pos: int = _attack_indicator_pos(indicators[i]) if i < indicators.size() else removed_pos
				pos_to_index[relocated_pos] = i
			i -= 1
		i += 1
	return {"indicators": indicators, "pos_to_index": pos_to_index}


# FogControl.getDiscovered(Team) (FogControl.java:100-102):
# Frame: fog Dictionary team_id -> {static_data, read} bool Arrays (arc Bits),
# fog_present bool models fog == null. Returns the stored static_data itself.
static func source_fog_control_get_discovered_state(fog: Dictionary, fog_present: bool, team_id: int) -> Dictionary:
	if not fog_present or not fog.has(team_id):
		return {"static_data": null}
	return {"static_data": fog[team_id].get("static_data")}


# FogControl.isDiscovered(Team, int, int) (FogControl.java:104-111):
# Frame: rules_fog/rules_static_fog bools, team_present models team == null,
# team_is_ai is the precomputed team.isAI() result, ww/wh world size.
# Delegates to the same-slice getDiscovered above, as Java does.
static func source_fog_control_is_discovered_state(fog: Dictionary, fog_present: bool, team_id: int, team_present: bool, team_is_ai: bool, rules_fog: bool, rules_static_fog: bool, ww: int, wh: int, x: int, y: int) -> Dictionary:
	if not rules_static_fog or not rules_fog or not team_present or team_is_ai:
		return {"discovered": true}
	var data: Variant = source_fog_control_get_discovered_state(fog, fog_present, team_id).get("static_data")
	if data == null:
		return {"discovered": false}
	if x < 0 or y < 0 or x >= ww or y >= wh:
		return {"discovered": false}
	var index: int = x + y * ww
	return {"discovered": index >= 0 and index < data.size() and data[index] == true}


# FogControl.isVisible(Team, float, float) (FogControl.java:113-115):
# Frame: tile_x/tile_y are the precomputed World.toTile results (toTile
# is a twin via N918, body not ported); delegates to the isVisibleTile
# function below exactly as Java delegates.
static func source_fog_control_is_visible_state(fog: Dictionary, fog_present: bool, team_id: int, team_present: bool, team_is_ai: bool, rules_fog: bool, ww: int, wh: int, tile_x: int, tile_y: int) -> Dictionary:
	return source_fog_control_is_visible_tile_state(fog, fog_present, team_id, team_present, team_is_ai, rules_fog, ww, wh, tile_x, tile_y)


# FogControl.isVisibleTile(Team, int, int) (FogControl.java:117-123):
# Frame: rules_fog bool only (staticFog not consulted), team_present models
# team == null, team_is_ai precomputed, ww/wh world size. Coordinates are
# clamped arc Mathf.clamp style: max(min(v, max), min).
static func source_fog_control_is_visible_tile_state(fog: Dictionary, fog_present: bool, team_id: int, team_present: bool, team_is_ai: bool, rules_fog: bool, ww: int, wh: int, x: int, y: int) -> Dictionary:
	if not rules_fog or not team_present or team_is_ai:
		return {"visible": true}
	if not fog_present or not fog.has(team_id):
		return {"visible": false}
	var read: Array = fog[team_id].get("read", [])
	var index: int = maxi(mini(x, ww - 1), 0) + maxi(mini(y, wh - 1), 0) * ww
	return {"visible": index >= 0 and index < read.size() and read[index] == true}


# FogControl.resetFog() (FogControl.java:125-127):
# Frame: fog Dictionary plus fog_present bool; Java assigns fog = null only.
static func source_fog_control_reset_fog_state(fog: Dictionary, fog_present: bool) -> Dictionary:
	return {"fog": null, "fog_present": false}


# FogControl.data(Team) (FogControl.java:129-131):
# Frame: fog Dictionary team_id -> FogData descriptor, fog_present
# models fog == null. Returns the stored entry itself, or null.
static func source_fog_control_data_state(fog: Dictionary, fog_present: bool, team_id: int) -> Dictionary:
	if not fog_present or not fog.has(team_id):
		return {"data": null}
	return {"data": fog[team_id]}


# FogControl.stop() (FogControl.java:133-148):
# Frame: thread-present flags plus event-queue Arrays.
# Java order is pinned in ops: cursor reset, fog nulled,
# static queue cleared and its thread interrupted/nulled,
# then the dynamic queue and thread the same way. Input
# queues are not mutated; cleared copies are returned.
static func source_fog_control_stop_state(static_thread_present: bool, dynamic_thread_present: bool, static_events: Array, dynamic_events: Array, last_entity_update_index: int, fog_present: bool) -> Dictionary:
	var ops: Array = ["reset_last_entity_update_index", "clear_fog", "clear_static_events"]
	var interrupted: Array = []
	if static_thread_present:
		ops.append("interrupt_static_thread")
		ops.append("clear_static_thread")
		interrupted.append("static")
	ops.append("clear_dynamic_events")
	if dynamic_thread_present:
		ops.append("interrupt_dynamic_thread")
		ops.append("clear_dynamic_thread")
		interrupted.append("dynamic")
	return {"last_entity_update_index": 0, "fog": null, "fog_present": false, "static_events": [], "dynamic_events": [], "static_thread_present": false, "dynamic_thread_present": false, "interrupted": interrupted, "ops": ops}


# FogControl.pushStaticBlocks(boolean) (FogControl.java:151-165):
# Frame: Bits/stream descriptor confirmed by main thread
# at numbering 2026-12-16. fog Dictionary team_id ->
# FogData descriptor, fog_present models fog != null,
# builds are descriptors with has_fog_radius/team_id/
# tile_x/tile_y/fog_radius (precomputed fogRadius()
# before arc Mathf.round floor(v + 0.5)). Created teams
# get fresh empty buffers (grown later by circle); the
# packed event goes through the pushEvent function
# below, as Java does, so static_fog off still creates
# FogData but queues nothing.
static func source_fog_control_push_static_blocks_state(initial: bool, fog: Dictionary, fog_present: bool, builds: Array, static_fog: bool, headless: bool, player_team_id: int, static_events: Array) -> Dictionary:
	var new_fog: Dictionary = fog.duplicate() if fog_present else {}
	var queue: Array = static_events.duplicate()
	var pushed_events: Array = []
	var created_teams: Array = []
	var handled: Array = []
	for build in builds:
		if build.get("has_fog_radius", false):
			var team_id: int = build.get("team_id", 0)
			if not new_fog.has(team_id):
				new_fog[team_id] = {"static_data": [], "read": [], "write": [], "last_dynamic_ms": 0, "dynamic_updated": true}
				created_teams.append(team_id)
			var radius: int = int(floor(build.get("fog_radius", 0.0) + 0.5))
			var event: int = (build.get("tile_x", 0) & 0xFFFF) | ((build.get("tile_y", 0) & 0xFFFF) << 16) | ((radius & 0xFFFF) << 32) | ((team_id & 0xFF) << 48)
			var pushed: Dictionary = source_fog_control_push_event_state(event, initial, static_fog, headless, player_team_id, queue)
			queue = pushed.get("static_events")
			pushed_events.append(event)
			handled.append(pushed.get("handled"))
	return {"fog": new_fog, "fog_present": true, "static_events": queue, "pushed_events": pushed_events, "created_teams": created_teams, "handled": handled}


# FogControl.pushEvent(long, boolean) (FogControl.java:168-175):
# Frame: static_fog/headless/player_team_id precomputed.
# The packed FogEvent long is unpacked in GD with the
# generated struct layout x16 y16 radius16 team8 (field
# declaration order, offsets 0/16/32/48). Without static
# fog the method returns before queueing or handling.
static func source_fog_control_push_event_state(event: int, skip_render: bool, static_fog: bool, headless: bool, player_team_id: int, static_events: Array) -> Dictionary:
	var event_team: int = (event >> 48) & 0xFF
	var result: Dictionary = {"event": event, "event_x": event & 0xFFFF, "event_y": (event >> 16) & 0xFFFF, "event_radius": (event >> 32) & 0xFFFF, "event_team": event_team, "added": false, "handled": false, "static_events": static_events.duplicate()}
	if not static_fog:
		return result
	var queue: Array = static_events.duplicate()
	queue.append(event)
	result["static_events"] = queue
	result["added"] = true
	result["handled"] = not skip_render and not headless and event_team == player_team_id
	return result


# FogControl.forceUpdate(Team, Building) (FogControl.java:177-187):
# Frame: fog Dictionary team_id -> FogData descriptor,
# fog_present models fog != null, fog_radius is the
# precomputed build.fogRadius() before arc Mathf.round
# (floor(v + 0.5)). A null fog under rules.fog is the
# Java NullPointerException at the fog[team.id] read.
# The event is packed in GD and pushed through the
# pushEvent function above, as Java does.
static func source_fog_control_force_update_state(team_id: int, build_team_id: int, tile_x: int, tile_y: int, fog_radius: float, rules_fog: bool, rules_static_fog: bool, headless: bool, player_team_id: int, fog: Dictionary, fog_present: bool, static_events: Array) -> Dictionary:
	var result: Dictionary = {"throws": false, "dynamic_updated": false, "pushed": false, "event": 0, "handled": false, "fog": fog if fog_present else null, "fog_present": fog_present, "static_events": static_events.duplicate()}
	if not rules_fog:
		return result
	if not fog_present:
		result["throws"] = true
		return result
	if not fog.has(team_id):
		return result
	var new_fog: Dictionary = fog.duplicate()
	var entry: Dictionary = fog[team_id].duplicate()
	entry["dynamic_updated"] = true
	new_fog[team_id] = entry
	result["fog"] = new_fog
	result["dynamic_updated"] = true
	if rules_static_fog:
		var radius: int = int(floor(fog_radius + 0.5))
		var event: int = (tile_x & 0xFFFF) | ((tile_y & 0xFFFF) << 16) | ((radius & 0xFFFF) << 32) | ((build_team_id & 0xFF) << 48)
		var pushed: Dictionary = source_fog_control_push_event_state(event, false, rules_static_fog, headless, player_team_id, static_events)
		result["event"] = event
		result["pushed"] = pushed.get("added")
		result["handled"] = pushed.get("handled")
		result["static_events"] = pushed.get("static_events")
	return result


# FogControl.update() (FogControl.java:189-316, N2839):
# Frame: entity/settings descriptor confirmed by main
# thread at numbering N2839. fog Dictionary team_id ->
# FogData descriptor, fog_present models fog == null;
# teams/units/flagged builds are descriptors with
# precomputed tile/fogRadius/isOnlyAI/time values.
# Threads are descriptors (priority NORM_PRIORITY-1=4,
# daemon, started); notify/updateStatic/updateDynamic
# are ops. Packed FogEvent x16 y16 radius16 team8.
static func source_fog_control_update_state(context: Dictionary) -> Dictionary:
	var ops: Array = []
	var fog_present: bool = context.get("fog_present", false)
	var fog: Dictionary = context.get("fog", {}).duplicate(true) if fog_present else {}
	if not fog_present:
		fog_present = true
		ops.append("create_fog")
	var static_fog: bool = context.get("static_fog", false)
	var loaded_static: bool = context.get("loaded_static", false)
	if static_fog and not loaded_static:
		ops.append("push_static_blocks")
		ops.append("update_static")
		loaded_static = true
	var static_thread: Variant = context.get("static_thread")
	if not context.get("static_thread_present", false):
		static_thread = {"name": "StaticFogThread", "priority": 4, "daemon": true, "started": true}
		ops.append("create_static_thread")
	var dynamic_thread: Variant = context.get("dynamic_thread")
	if not context.get("dynamic_thread_present", false):
		dynamic_thread = {"name": "DynamicFogThread", "priority": 4, "daemon": true, "started": true}
		ops.append("create_dynamic_thread")
	var dynamic_event_queue: Array = []
	ops.append("clear_dynamic_event_queue")
	var static_events: Array = context.get("static_events", []).duplicate()
	var dynamic_events: Array = context.get("dynamic_events", []).duplicate()
	var unit_event_queue: Array = context.get("unit_event_queue", []).duplicate()
	var visited: Array = []
	var last_index: int = context.get("last_entity_update_index", 0)
	var headless_checked: bool = false
	var build_size_checked: bool = false
	var throws: bool = false
	if context.get("rules_fog", false):
		headless_checked = true
		if not context.get("headless", false):
			build_size_checked = true
			var size: int = context.get("build_size", 0)
			if size > 0:
				var chunks: int = mini(5, size)
				var iterated: int = maxi(1, size / chunks)
				var i: int = last_index - int(last_index / size) * size if last_index >= 0 else -((-last_index) % size)
				if i < 0:
					throws = true
				else:
					var steps: int = 0
					while steps < iterated:
						visited.append(i)
						steps += 1
						i += 1
						if i >= size:
							i = 0
					last_index = i
	var created_teams: Array = []
	var pushed_events: Array = []
	var flushed_teams: Array = []
	var time_checked_teams: Array = []
	var ww: int = context.get("ww", 0)
	if not throws:
		for team in context.get("teams", []):
			if team.get("only_ai", false):
				continue
			unit_event_queue = []
			var team_id: int = team.get("team_id", 0)
			if not fog.has(team_id):
				fog[team_id] = {"static_data": [], "read": [], "write": [], "last_dynamic_ms": 0, "dynamic_updated": true}
				created_teams.append(team_id)
			var entry: Dictionary = fog[team_id].duplicate(true)
			for unit in team.get("units", []):
				if unit.get("fog_radius", 0.0) <= 0.0:
					continue
				var tx: int = unit.get("tile_x", 0)
				var ty: int = unit.get("tile_y", 0)
				var pos: int = tx + ty * ww
				var event: int = (tx & 0xFFFF) | ((ty & 0xFFFF) << 16) | ((int(unit.get("fog_radius", 0.0)) & 0xFFFF) << 32) | ((team_id & 0xFF) << 48)
				unit_event_queue.append(event)
				if unit.get("last_fog_pos", 0) != pos:
					if static_fog:
						static_events.append(event)
					pushed_events.append(event)
					entry["dynamic_updated"] = true
			if entry.get("dynamic_updated", false):
				time_checked_teams.append(team_id)
				if team.get("time_since_ms", 0) > 40:
					entry["dynamic_updated"] = false
					entry["last_dynamic_ms"] = team.get("now_ms", 0)
					for build in team.get("flagged_builds", []):
						var radius: int = int(floor(build.get("fog_radius", 0.0) + 0.5))
						dynamic_event_queue.append((build.get("tile_x", 0) & 0xFFFF) | ((build.get("tile_y", 0) & 0xFFFF) << 16) | ((radius & 0xFFFF) << 32) | ((build.get("team_id", team_id) & 0xFF) << 48))
					dynamic_event_queue.append_array(unit_event_queue)
					flushed_teams.append(team_id)
			fog[team_id] = entry
	var just_loaded: bool = context.get("just_loaded", false)
	if not throws and dynamic_event_queue.size() > 0:
		dynamic_events = dynamic_event_queue.duplicate()
		dynamic_event_queue = []
		if just_loaded:
			ops.append("update_dynamic_bits256")
			just_loaded = false
		ops.append("notify_dynamic")
	var static_size_checked: bool = false
	var static_thread_checked: bool = false
	if not throws and static_fog:
		static_size_checked = true
		if static_events.size() > 0:
			static_thread_checked = true
			ops.append("notify_static")
	return {"fog": fog, "fog_present": fog_present, "loaded_static": loaded_static, "static_thread": static_thread, "dynamic_thread": dynamic_thread, "dynamic_event_queue": dynamic_event_queue, "dynamic_events": dynamic_events, "static_events": static_events, "unit_event_queue": unit_event_queue, "visited_builds": visited, "last_entity_update_index": last_index, "just_loaded": just_loaded, "created_teams": created_teams, "pushed_events": pushed_events, "flushed_teams": flushed_teams, "time_checked_teams": time_checked_teams, "headless_checked": headless_checked, "build_size_checked": build_size_checked, "static_size_checked": static_size_checked, "static_thread_checked": static_thread_checked, "throws": throws, "ops": ops}


# FogControl.StaticFogThread.run() (FogControl.java:
# 325-342, N2839): one descriptor iteration of the
# thread loop. InterruptedException while waiting
# returns (thread ends); any other Exception from
# updateStatic is swallowed silently.
static func source_fog_control_static_thread_run_state(context: Dictionary) -> Dictionary:
	var ops: Array = ["wait_notify_static"]
	if context.get("interrupted", false):
		ops.append("return")
		return {"returned": true, "updated": false, "loop_continues": false, "ops": ops}
	ops.append("update_static")
	if context.get("update_throws", false):
		ops.append("swallow_exception")
	return {"returned": false, "updated": true, "loop_continues": true, "ops": ops}


# FogControl.updateStatic() (FogControl.java:345-360):
# Frame: Bits/stream descriptor confirmed by main thread
# at numbering 2026-12-16. Packed FogEvent longs are
# unpacked in GD (x16 y16 radius16 team8); circle is
# the already-ported function below. A null fog with
# at least one queued event is the Java
# NullPointerException at the fog[team] read; with an
# empty queue fog is never dereferenced. The queue is
# cleared even when every team data is null.
static func source_fog_control_update_static_state(fog: Dictionary, fog_present: bool, static_events: Array, ww: int, wh: int) -> Dictionary:
	var new_fog: Dictionary = fog.duplicate()
	var applied: int = 0
	for event in static_events:
		if not fog_present:
			return {"fog": fog, "static_events": static_events.duplicate(), "applied": applied, "throws": true}
		var team: int = (event >> 48) & 0xFF
		if new_fog.has(team):
			var entry: Dictionary = new_fog[team].duplicate()
			entry["static_data"] = source_fog_control_circle_state(entry.get("static_data", []), ww, wh, event & 0xFFFF, (event >> 16) & 0xFFFF, (event >> 32) & 0xFFFF).get("bits")
			new_fog[team] = entry
			applied += 1
	return {"fog": new_fog, "static_events": [], "applied": applied, "throws": false}


# FogControl.DynamicFogThread.run() (FogControl.java:
# 370-392, N2839): one descriptor iteration of the
# thread loop. InterruptedException while waiting
# returns (thread ends); any other Exception from
# updateDynamic(cleared) printStackTrace, unlike the
# static thread. cleared identity passthrough.
static func source_fog_control_dynamic_thread_run_state(context: Dictionary) -> Dictionary:
	var ops: Array = ["wait_notify_dynamic"]
	if context.get("interrupted", false):
		ops.append("return")
		return {"returned": true, "updated": false, "loop_continues": false, "cleared": context.get("cleared"), "ops": ops}
	ops.append("update_dynamic")
	if context.get("update_throws", false):
		ops.append("print_stack_trace")
	return {"returned": false, "updated": true, "loop_continues": true, "cleared": context.get("cleared"), "ops": ops}


# FogControl.updateDynamic(Bits) (FogControl.java:395-437):
# Frame: Bits/stream descriptor confirmed by main thread
# at numbering 2026-12-16. cleared is a bool Array
# cleared first (input content is discarded, as Java
# cleared.clear()); radius <= 0 events skip before the
# fog dereference, so a null fog only throws on a
# positive-radius event. The write buffer is cleared
# once per team (first event), circles draw at rad + 1,
# then read/write swap for every cleared team.
static func source_fog_control_update_dynamic_state(cleared: Array, fog: Dictionary, fog_present: bool, dynamic_events: Array, ww: int, wh: int) -> Dictionary:
	var new_cleared: Array = []
	new_cleared.resize(256)
	new_cleared.fill(false)
	var new_fog: Dictionary = fog.duplicate()
	for event in dynamic_events:
		var rad: int = (event >> 32) & 0xFFFF
		if rad <= 0:
			continue
		if not fog_present:
			return {"cleared": new_cleared, "fog": fog, "dynamic_events": dynamic_events.duplicate(), "swapped": [], "throws": true}
		var team: int = (event >> 48) & 0xFF
		if new_fog.has(team):
			var entry: Dictionary = new_fog[team].duplicate()
			if not new_cleared[team]:
				new_cleared[team] = true
				var wiped: Array = entry.get("write", []).duplicate()
				wiped.fill(false)
				entry["write"] = wiped
			entry["write"] = source_fog_control_circle_state(entry.get("write", []), ww, wh, event & 0xFFFF, (event >> 16) & 0xFFFF, rad + 1).get("bits")
			new_fog[team] = entry
	var swapped: Array = []
	for i in range(256):
		if new_cleared[i]:
			var entry: Dictionary = new_fog[i].duplicate()
			var temp: Variant = entry.get("read", [])
			entry["read"] = entry.get("write", [])
			entry["write"] = temp
			new_fog[i] = entry
			swapped.append(i)
	return {"cleared": new_cleared, "fog": new_fog, "dynamic_events": [], "swapped": swapped, "throws": false}


# FogControl.write(DataOutput) (FogControl.java:440-473):
# Frame: Bits/stream descriptor confirmed by main thread
# at numbering 2026-12-16 (stream-descriptor for the
# RLE, precedent N2797 writeMap). Bytes are returned
# as an int Array in stream order: writeByte(used) wraps
# at 256 teams, writeShort is big-endian with short
# narrowing, teams ascend, each run caps at 127 with
# the sign bit for set bits over ww * wh positions
# (not the world size written in the header). A null
# fog is the Java NullPointerException at fog[i].
static func source_fog_control_write_state(fog: Dictionary, fog_present: bool, ww: int, wh: int, world_width: int, world_height: int) -> Dictionary:
	if not fog_present:
		return {"bytes": [], "used": 0, "throws": true}
	var used: int = 0
	for i in range(256):
		if fog.has(i):
			used += 1
	var bytes: Array = [used & 0xFF, (world_width >> 8) & 0xFF, world_width & 0xFF, (world_height >> 8) & 0xFF, world_height & 0xFF]
	for i in range(256):
		if fog.has(i):
			bytes.append(i & 0xFF)
			var data: Array = fog[i].get("static_data", [])
			var size: int = ww * wh
			var pos: int = 0
			while pos < size:
				var consecutives: int = 0
				var cur: bool = pos < data.size() and data[pos] == true
				while consecutives < 127 and pos < size:
					var bit: bool = pos < data.size() and data[pos] == true
					if cur != bit:
						break
					consecutives += 1
					pos += 1
				var mask: int = 0x80 if cur else 0
				bytes.append(mask | consecutives)
	return {"bytes": bytes, "used": used, "throws": false}


# FogControl.read(DataInput) (FogControl.java:476-507):
# Frame: Bits/stream descriptor confirmed by main thread
# at numbering 2026-12-16 (stream-descriptor for the
# RLE, precedent N2797 writeMap). Bytes are consumed
# in order; running out is the Java EOFException
# envelope with the partial fog kept. readShort is
# signed, so negative dims make len negative and the
# RLE loop never runs (the team FogData is still
# created, replacing any old entry). Sign runs set
# [pos, pos + consec) and may overshoot len, growing
# the Bits; consec 0 only advances the stream.
static func source_fog_control_read_state(fog: Dictionary, fog_present: bool, bytes: Array) -> Dictionary:
	var new_fog: Dictionary = fog.duplicate() if fog_present else {}
	var cursor: int = 0
	if cursor >= bytes.size():
		return {"fog": new_fog, "fog_present": true, "ww": 0, "wh": 0, "teams": 0, "throws": true, "throw_kind": "EOFException", "consumed": cursor}
	var teams: int = bytes[cursor] & 0xFF
	cursor += 1
	if cursor + 4 > bytes.size():
		return {"fog": new_fog, "fog_present": true, "ww": 0, "wh": 0, "teams": teams, "throws": true, "throw_kind": "EOFException", "consumed": bytes.size()}
	var w: int = wrapi(((bytes[cursor] & 0xFF) << 8) | (bytes[cursor + 1] & 0xFF), -32768, 32768)
	var h: int = wrapi(((bytes[cursor + 2] & 0xFF) << 8) | (bytes[cursor + 3] & 0xFF), -32768, 32768)
	cursor += 4
	var length: int = w * h
	for ti in range(teams):
		if cursor >= bytes.size():
			return {"fog": new_fog, "fog_present": true, "ww": w, "wh": h, "teams": teams, "throws": true, "throw_kind": "EOFException", "consumed": cursor}
		var team: int = bytes[cursor] & 0xFF
		cursor += 1
		var bools: Array = []
		if length > 0:
			bools.resize(length)
			bools.fill(false)
		var pos: int = 0
		while pos < length:
			if cursor >= bytes.size():
				new_fog[team] = {"static_data": bools, "read": [], "write": [], "last_dynamic_ms": 0, "dynamic_updated": true}
				return {"fog": new_fog, "fog_present": true, "ww": w, "wh": h, "teams": teams, "throws": true, "throw_kind": "EOFException", "consumed": cursor}
			var data: int = bytes[cursor] & 0xFF
			cursor += 1
			var sign: bool = (data & 0x80) != 0
			var consec: int = data & 0x7F
			if sign:
				if bools.size() < pos + consec:
					var old_size: int = bools.size()
					bools.resize(pos + consec)
					for index in range(old_size, pos + consec):
						bools[index] = false
				for index in range(pos, pos + consec):
					bools[index] = true
			pos += consec
		new_fog[team] = {"static_data": bools, "read": [], "write": [], "last_dynamic_ms": 0, "dynamic_updated": true}
	return {"fog": new_fog, "fog_present": true, "ww": w, "wh": h, "teams": teams, "throws": false, "throw_kind": null, "consumed": cursor}


# FogControl.shouldWrite() (FogControl.java:509-512):
# Frame: rules_fog/rules_static_fog bools, fog_present models fog != null.
static func source_fog_control_should_write_state(rules_fog: bool, rules_static_fog: bool, fog_present: bool) -> Dictionary:
	return {"should_write": rules_fog and rules_static_fog and fog_present}


# FogControl.circle(Bits, int, int, int) (FogControl.java:514-536):
# Frame: arc Bits as a bool Array (row-major x + y*ww) plus ww/wh.
# Integer midpoint algorithm copied from Java, calling the hline
# function below; returns the mutated copy.
static func source_fog_control_circle_state(bits: Array, ww: int, wh: int, x: int, y: int, radius: int) -> Dictionary:
	var result: Array = _fog_control_bits_grown(bits, ww, wh)
	var f: int = 1 - radius
	var dd_fx: int = 1
	var dd_fy: int = -2 * radius
	var px: int = 0
	var py: int = radius
	result = source_fog_control_hline_state(result, ww, wh, x, x, y + radius).get("bits")
	result = source_fog_control_hline_state(result, ww, wh, x, x, y - radius).get("bits")
	result = source_fog_control_hline_state(result, ww, wh, x - radius, x + radius, y).get("bits")
	while px < py:
		if f >= 0:
			py -= 1
			dd_fy += 2
			f += dd_fy
		px += 1
		dd_fx += 2
		f += dd_fx
		result = source_fog_control_hline_state(result, ww, wh, x - px, x + px, y + py).get("bits")
		result = source_fog_control_hline_state(result, ww, wh, x - px, x + px, y - py).get("bits")
		result = source_fog_control_hline_state(result, ww, wh, x - py, x + py, y + px).get("bits")
		result = source_fog_control_hline_state(result, ww, wh, x - py, x + py, y - px).get("bits")
	return {"bits": result}


# FogControl.hline(Bits, int, int, int) (FogControl.java:539-557):
# Frame: arc Bits as a bool Array plus ww/wh. Swap/clamp/reject order
# copied from Java; the range-set covers both endpoints inclusive.
static func source_fog_control_hline_state(bits: Array, ww: int, wh: int, x1: int, x2: int, y: int) -> Dictionary:
	var result: Array = _fog_control_bits_grown(bits, ww, wh)
	if y < 0 or y >= wh:
		return {"bits": result}
	if x1 > x2:
		var tmp: int = x1
		x1 = x2
		x2 = tmp
	if x1 >= ww:
		return {"bits": result}
	if x2 < 0:
		return {"bits": result}
	if x1 < 0:
		x1 = 0
	if x2 >= ww:
		x2 = ww - 1
	x2 += 1
	var off: int = y * ww
	for index in range(off + x1, off + x2):
		result[index] = true
	return {"bits": result}


static func _fog_control_bits_grown(bits: Array, ww: int, wh: int) -> Array:
	var result: Array = bits.duplicate()
	if result.size() < ww * wh:
		var old_size: int = result.size()
		result.resize(ww * wh)
		for index in range(old_size, ww * wh):
			result[index] = false
	return result


# EventType.BuildDamageEvent.set (EventType.java:382, N2699):
# Frame: event Dictionary mutated in place and returned
# as itself (Java return this); fields are descriptor
# tokens stored by identity. No event is fired.
static func source_event_type_build_damage_event_set_state(build: Variant, source: Variant, event: Dictionary) -> Dictionary:
	event["build"] = build
	event["source"] = source
	return {"event": event, "build": event["build"], "source": event["source"]}

# EventType.TilePreChangeEvent.set (EventType.java:397, N2699):
# Frame: event Dictionary mutated in place and returned
# as itself (Java return this); fields are descriptor
# tokens stored by identity. No event is fired.
static func source_event_type_tile_pre_change_event_set_state(tile: Variant, event: Dictionary) -> Dictionary:
	event["tile"] = tile
	return {"event": event, "tile": event["tile"]}

# EventType.TileChangeEvent.set (EventType.java:411, N2699):
# Frame: event Dictionary mutated in place and returned
# as itself (Java return this); fields are descriptor
# tokens stored by identity. No event is fired.
static func source_event_type_tile_change_event_set_state(tile: Variant, event: Dictionary) -> Dictionary:
	event["tile"] = tile
	return {"event": event, "tile": event["tile"]}

# EventType.TileFloorChangeEvent.set (EventType.java:425, N2699):
# Frame: event Dictionary mutated in place and returned
# as itself (Java return this); fields are descriptor
# tokens stored by identity. No event is fired.
static func source_event_type_tile_floor_change_event_set_state(tile: Variant, previous: Variant, floor: Variant, event: Dictionary) -> Dictionary:
	event["tile"] = tile
	event["previous"] = previous
	event["floor"] = floor
	return {"event": event, "tile": event["tile"], "previous": event["previous"], "floor": event["floor"]}

# EventType.TileOverlayChangeEvent.set (EventType.java:441, N2699):
# Frame: event Dictionary mutated in place and returned
# as itself (Java return this); fields are descriptor
# tokens stored by identity. No event is fired.
static func source_event_type_tile_overlay_change_event_set_state(tile: Variant, previous: Variant, overlay: Variant, event: Dictionary) -> Dictionary:
	event["tile"] = tile
	event["previous"] = previous
	event["overlay"] = overlay
	return {"event": event, "tile": event["tile"], "previous": event["previous"], "overlay": event["overlay"]}

# EventType.BuildTeamChangeEvent.set (EventType.java:457, N2699):
# Frame: event Dictionary mutated in place and returned
# as itself (Java return this); fields are descriptor
# tokens stored by identity. No event is fired.
# Assignment order is faithful: build is assigned
# before previous, as in the Java body.
static func source_event_type_build_team_change_event_set_state(previous: Variant, build: Variant, event: Dictionary) -> Dictionary:
	event["build"] = build
	event["previous"] = previous
	return {"event": event, "build": event["build"], "previous": event["previous"]}

# EventType.UnitDamageEvent.set (EventType.java:625, N2699):
# Frame: event Dictionary mutated in place and returned
# as itself (Java return this); fields are descriptor
# tokens stored by identity. No event is fired.
static func source_event_type_unit_damage_event_set_state(unit: Variant, bullet: Variant, event: Dictionary) -> Dictionary:
	event["unit"] = unit
	event["bullet"] = bullet
	return {"event": event, "unit": event["unit"], "bullet": event["bullet"]}

# GameState.set(State) (core/GameState.java:60-66, N2885):
# Event descriptor: same state returns without firing;
# on change the StateChangeEvent(from, to) fires BEFORE
# the assignment, so handlers still read the old state.
# Ops pin that order: fire first, then assign.
static func source_game_state_set_state(current_state: Variant, astate: Variant) -> Dictionary:
	if current_state == astate:
		return {"state": current_state, "changed": false, "ops": []}
	var ops: Array = [["fire", "StateChangeEvent", current_state, astate], ["assign", astate]]
	return {"state": astate, "changed": true, "ops": ops}
