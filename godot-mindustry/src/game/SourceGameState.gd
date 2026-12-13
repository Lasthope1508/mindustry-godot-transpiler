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
