extends RefCounted
class_name SourceUniverseState


# Universe family (N2633, batch C8-31
# SLOT-A15 -- Tier A). Three accessors of
# mindustry.game.Universe (Universe.java):
# turn (47), secondsMod (273), secondsf (289).
# All inputs are precomputed frame values -- no live
# universe object is read. Function order follows
# the Java order within the family.



# Universe.updateGlobal() (Universe.java:40-45, N2774):
# planet descriptors {name, has_parent} in visited
# order; only parentless planets emit update_planet.
static func source_universe_update_global_state(planets: Array) -> Dictionary:
	var updated: Array = []
	var ops: Array = []
	for planet in planets:
		if not planet.get("has_parent", false):
			updated.append(planet.get("name"))
			ops.append(["update_planet", planet.get("name")])
	return {"updated": updated, "ops": ops}


# Universe.turn() (Universe.java.java:47-49):
#     public int turn(){
#         return turn;
# Frame: turn is a plain field read; no live tick is involved.
# Frame: Java int maps to GD int (64-bit).
static func source_universe_turn_state(turn: int) -> Dictionary:
	return {"turn": turn}



# Universe.updatePlanet(Planet) (Universe.java:51-60,
# N2774): private recursive helper; position zeroed,
# addParentOffset callee-result vector added, parent
# position added only when parent present, children
# recursed as descriptors in visited order.
static func source_universe_update_planet_state(planet_name: String, parent_offset: Array, parent_present: bool, parent_position: Array, children: Array) -> Dictionary:
	var position: Array = [float(parent_offset[0]), float(parent_offset[1]), float(parent_offset[2])]
	var ops: Array = [["set_zero"], ["add_parent_offset", planet_name]]
	if parent_present:
		position = [position[0] + float(parent_position[0]), position[1] + float(parent_position[1]), position[2] + float(parent_position[2])]
		ops.append(["add_parent_position"])
	var children_updated: Array = []
	for child in children:
		children_updated.append(child)
		ops.append(["update_planet", child])
	return {"position": position, "ops": ops, "children_updated": children_updated}


# Universe.update() (Universe.java:63-97, N2811):
# entity/file descriptor frame confirmed by main thread
# 2026-12-16. Time only advances when not a net client;
# turnCounter resets to 0 (not modulo) at turnDuration,
# seconds take the truncated secondCounter and save fires
# when seconds % 10 == 1. Lighting alpha is the clamped
# Mathf.map of sector light; ambient a = 1 - alpha and
# lighting is off exactly when alpha equals 1 (eps 1e-6).
static func source_universe_update_state(net_client: bool, delta: float, second_counter: float, turn_counter: float, turn_duration: float, seconds: int, has_sector: bool, update_lighting: bool, preset_present: bool, preset_no_lighting: bool, light: float, light_src_from: float, light_src_to: float, light_dst_from: float, light_dst_to: float, ambient_a: float, lighting: bool) -> Dictionary:
	var ops: Array = []
	var sc := second_counter
	var tc := turn_counter
	var secs := seconds
	if not net_client:
		sc = PackedFloat32Array([sc + delta / 60.0])[0]
		tc = PackedFloat32Array([tc + delta])[0]
		if tc >= turn_duration:
			tc = 0.0
			ops.append(["run_turn"])
		if sc >= 1.0:
			secs += int(sc)
			sc = PackedFloat32Array([fmod(sc, 1.0)])[0]
			if secs % 10 == 1:
				ops.append(["save"])
	var applied := false
	var alpha: Variant = null
	var out_a := ambient_a
	var out_lighting := lighting
	if has_sector and update_lighting and not (preset_present and preset_no_lighting):
		applied = true
		var mapped := light_dst_from + (light - light_src_from) * (light_dst_to - light_dst_from) / (light_src_to - light_src_from)
		var clamped := mapped
		if is_nan(mapped):
			clamped = mapped
		else:
			clamped = maxf(minf(mapped, 1.0), 0.0)
		alpha = PackedFloat32Array([clamped])[0]
		out_a = PackedFloat32Array([1.0 - float(alpha)])[0]
		out_lighting = absf(float(alpha) - 1.0) > 0.000001
	return {"second_counter": sc, "turn_counter": tc, "seconds": secs, "ops": ops, "ambient_a": out_a, "lighting": out_lighting, "lighting_applied": applied, "alpha": alpha}


# Universe.clearLoadoutInfo (Universe.java:99-106):
# lastLoadout nulled, launch resources replaced with a
# fresh empty seq, four settings keys removed as a
# descriptor list in Java order.
static func source_universe_clear_loadout_info_state(last_loadout: Variant, last_launch_resources: Variant) -> Dictionary:
	return {"last_loadout": null, "last_launch_resources": {"values": []}, "settings_removed": ["launch-resources-seq", "lastloadout-core-shard", "lastloadout-core-nucleus", "lastloadout-core-foundation"]}


# Universe.getLaunchResources (Universe.java:108-111):
# the settings-json parse result arrives precomputed;
# an absent key yields a fresh empty seq. The field is
# set and returned as the same descriptor.
static func source_universe_get_launch_resources_state(settings_value: Variant) -> Dictionary:
	var resources: Dictionary = settings_value if settings_value != null else {"values": []}
	return {"last_launch_resources": resources, "settings_key": "launch-resources-seq"}



# Universe.updateLaunchResources(ItemSeq)
# (Universe.java:113-116, N2774): field assigned
# first, then settings putJson descriptor with the
# verbatim key; stacks identity kept.
static func source_universe_update_launch_resources_state(stacks: Variant) -> Dictionary:
	return {"last_launch_resources": stacks, "settings_key": "launch-resources-seq", "ops": [["put_json", "launch-resources-seq", stacks]]}


# Universe.updateLoadout(CoreBlock) (Universe.java:119-121):
#     public void updateLoadout(CoreBlock block){
#         updateLoadout(block, new Schematic(Seq.with(new Stile(block, 0, 0, null, (byte)0)), new StringMap(), block.size, block.size));
# Frame: GD returns the delegate descriptor for the two-arg
# call; the callee settings-write body is not ported here.
static func source_universe_update_loadout_state(block_name: String, block_size: int) -> Dictionary:
	return {"block": block_name, "schematic": {"tiles": [{"block": block_name, "x": 0, "y": 0, "config": null, "rotation": 0}], "tags": {}, "width": block_size, "height": block_size}}


# Universe.updateLoadout(CoreBlock, Schematic) (N2777):
# Frame: settings key lastloadout-+block.name built in GD,
# value empty when schem file null else nameWithoutExtension
# descriptor, lastLoadout identity. Distinct from
# updateLoadout(CoreBlock) N2720.
static func source_universe_update_loadout_schematic_state(block_name: String, schem: Dictionary) -> Dictionary:
	var key := "lastloadout-" + block_name
	var value: String = "" if schem.get("file_name_without_extension") == null else str(schem.get("file_name_without_extension"))
	return {"ops": [["settings_put", key, value]], "key": key, "value": value, "last_loadout": schem}


# Universe.getLastLoadout() (Universe.java:129-132):
#     public Schematic getLastLoadout(){
#         if(lastLoadout == null) lastLoadout = state.rules.sector == null || state.rules.sector.planet.generator == null ? Loadouts.basicShard : state.rules.sector.planet.generator.defaultLoadout;
# Frame: Sector and generator presence are precomputed flags;
# the ternary and its short-circuit are mirrored exactly.
static func source_universe_get_last_loadout_state(last_loadout: Variant, has_sector: bool, has_generator: bool, basic_shard: Dictionary, generator_default: Dictionary) -> Dictionary:
	if last_loadout != null:
		return {"last_loadout": last_loadout}
	var chosen: Dictionary = basic_shard if not has_sector or not has_generator else generator_default
	return {"last_loadout": chosen}


# Universe.getLoadout(CoreBlock) (N2742, Universe.java:136-148):
# schematics-null returns the basicShard descriptor before any
# settings read; otherwise the first loadout whose non-null file
# name matches the settings value wins, else the first loadout,
# else null -- the Java ternary order verbatim.
static func source_universe_get_loadout_state(schematics_null: bool, core_name: String, settings_file: String, loadouts: Array, basic_shard: Dictionary) -> Dictionary:
	if schematics_null:
		return {"loadout": basic_shard, "settings_key": "", "found": false, "used_first": false}
	var settings_key := "lastloadout-" + core_name
	for schem in loadouts:
		if schem.get("file") != null and schem.get("file") == settings_file:
			return {"loadout": schem, "settings_key": settings_key, "found": true, "used_first": false}
	if not loadouts.is_empty():
		return {"loadout": loadouts[0], "settings_key": settings_key, "found": false, "used_first": true}
	return {"loadout": null, "settings_key": settings_key, "found": false, "used_first": false}


# Universe.runTurn() (Universe.java:151-267, N2839):
# Frame: entity/settings descriptor confirmed by main
# thread at numbering N2839. Planets/sectors/items are
# descriptors; chance/random/callee results precomputed
# (chance_result, random_2_4). turnDuration, invasion
# grace 20 and base chance 1/100 are Java constants
# passed as context values with those defaults.
static func source_universe_run_turn_state(context: Dictionary) -> Dictionary:
	var ops: Array = []
	var events: Array = []
	var transfers: Array = []
	var skipped_planets: Array = []
	var chance_checked: Array = []
	var turn: int = context.get("turn", 0) + 1
	var turn_duration: float = context.get("turn_duration", 7200.0)
	var new_seconds: int = int(turn_duration / 60.0)
	var current: Variant = context.get("current_planet")
	var current_group: Array = context.get("current_update_group", [])
	var planets: Array = context.get("planets", []).duplicate(true)
	var rules: Dictionary = {}
	for planet in planets:
		var pname: String = planet.get("name", "")
		if current != null and current != pname and not current_group.has(pname) and not planet.get("update_group", []).has(current):
			skipped_planets.append(pname)
			continue
		var sectors: Array = planet.get("sectors", [])
		if planet.get("legacy_launch_pads", false):
			for sector in sectors:
				if sector.get("has_base", false) and not sector.get("being_played", false):
					sector["last_imported"] = {}
					ops.append(["clear_last_imported", sector.get("id")])
			for sector in sectors:
				if sector.get("has_base", false) and not sector.get("being_played", false) and not sector.get("attacked", false):
					var dest: Variant = sector.get("destination")
					if dest != null and dest.get("has_base", false) and dest.get("planet", "") == pname:
						var items: Dictionary = {}
						for item in sector.get("export", {}):
							items[item] = int(sector["export"][item] * new_seconds)
						for target in sectors:
							if target.get("id") == dest.get("id"):
								for item in items:
									target["items"][item] = target["items"].get(item, 0) + items[item]
									target["last_imported"][item] = target["last_imported"].get(item, 0) + items[item]
						transfers.append({"from": sector.get("id"), "to": dest.get("id"), "items": items})
						ops.append(["export_transfer", sector.get("id"), dest.get("id")])
		for sector in sectors:
			if not sector.get("has_base", false):
				continue
			if sector.get("import_rate_cache_present", false):
				ops.append(["refresh_import_rates", sector.get("id")])
			if sector.get("attacked", false):
				sector["minutes_captured"] = 0.0
			else:
				sector["minutes_captured"] = sector.get("minutes_captured", 0.0) + turn_duration / 60.0 / 60.0
			if sector.get("attacked", false):
				continue
			if not sector.get("being_played", false):
				for item in sector.get("production", {}):
					var add: int = mini(int(sector["production"][item] * new_seconds), sector.get("storage_capacity", 0) - sector["items"].get(item, 0))
					sector["items"][item] = sector["items"].get(item, 0) + add
				if planet.get("legacy_launch_pads", false):
					for item in sector.get("export", {}):
						var prod_mean: float = sector.get("production", {}).get(item, 0.0)
						if sector["items"].get(item, 0) <= 0 and prod_mean < 0.0 and sector["export"][item] > 0.0:
							sector["export"][item] = minf(sector["last_imported"].get(item, 0) / float(new_seconds), sector["export"][item])
				for item in sector["items"]:
					if sector["items"][item] < 0:
						sector["items"][item] = 0
				ops.append(["save_info", sector.get("id")])
			if planet.get("sector_invasion", false) and sector.get("minutes_captured", 0.0) > 20.0 and sector.get("has_spawns", false):
				var count: int = 0
				for near in sector.get("near", []):
					if near.get("has_enemy_base", false) and not near.get("has_base", false) and (not near.get("preset_present", false) or not near.get("preset_require_unlock", false)):
						count += 1
				if count > 0:
					chance_checked.append(sector.get("id"))
					ops.append(["invasion_chance", sector.get("id"), 0.01 * (0.8 + (count - 1) * 0.3)])
					if sector.get("chance_result", false):
						var wave_max: int = maxi(sector.get("win_wave", 0), sector.get("state_wave", 0) if sector.get("being_played", false) else sector.get("wave", 0)) + sector.get("random_2_4", 0) * 5
						if sector.get("being_played", false):
							rules = {"win_wave": wave_max, "waves": true, "attack_mode": false}
							ops.append("apply_campaign_rules")
							if sector.get("net_server", false):
								ops.append("call_set_rules")
						else:
							sector["win_wave"] = wave_max
							sector["waves"] = true
							sector["attack"] = false
							ops.append(["save_info", sector.get("id")])
						events.append("sector_invasion")
		planet["sectors"] = sectors
	events.append("turn")
	ops.append("save")
	return {"turn": turn, "new_seconds_passed": new_seconds, "planets": planets, "skipped_planets": skipped_planets, "transfers": transfers, "chance_checked": chance_checked, "rules": rules, "events": events, "save_called": true, "ops": ops}


# Universe.updateNetSeconds(int) (N2722, Universe.java:269-271):
# plain assignment of the netSeconds field; GD returns the new
# field value.
static func source_universe_update_net_seconds_state(value: int) -> Dictionary:
	return {"net_seconds": value}


# Universe.secondsMod(float, float) (Universe.java.java:273-275):
#     public float secondsMod(float mod, float scale){
#         return (seconds() / scale) % mod;
# Frame: seconds() is NOT called live: it calls net.client() (Universe.java:278), twin-pending via N804 -- the frame hands the precomputed seconds value.
# Frame: Java % on float is fmod; GD uses fmod(float(seconds) / scale, mod), never % on int.
static func source_universe_seconds_mod_state(seconds: int, mod: float, scale: float) -> Dictionary:
	return {"seconds_mod": fmod(float(seconds) / scale, mod)}


# Universe.seconds() (N2722, Universe.java:277-280): the
# net-client flag arrives precomputed; Net.client() itself is
# twin-pending via N804 and is not ported here. GD mirrors the
# ternary between netSeconds and seconds.
static func source_universe_seconds_state(net_client: bool, net_seconds: int, seconds: int) -> Dictionary:
	return {"seconds": net_seconds if net_client else seconds}


# Universe.setSeconds(float) (N2742, Universe.java:282-287):
# Java (int) cast truncates toward zero, NaN becomes 0 and
# infinities saturate at the int32 bounds; secondCounter keeps
# the remainder, then the same-slice save sibling writes both
# settings keys.
static func source_universe_set_seconds_state(seconds_value: float, turn: int) -> Dictionary:
	var truncated := 0
	if is_nan(seconds_value):
		truncated = 0
	elif seconds_value >= 2147483647.0:
		truncated = 2147483647
	elif seconds_value <= -2147483648.0:
		truncated = -2147483648
	else:
		truncated = int(seconds_value)
	var saved := source_universe_save_state(truncated, turn)
	return {"seconds": truncated, "second_counter": seconds_value - float(truncated), "settings_puts": saved.get("settings_puts")}


# Universe.secondsf() (Universe.java.java:289-291):
#     public float secondsf(){
#         return seconds() + secondCounter;
# Frame: seconds() is NOT called live: it calls net.client() (Universe.java:278), twin-pending via N804 -- the frame hands the precomputed seconds value.
# Frame: secondCounter is a plain field read; the frame hands its fractional value.
static func source_universe_secondsf_state(seconds: int, second_counter: float) -> Dictionary:
	return {"secondsf": float(seconds) + second_counter}


# Universe.save() (N2742, Universe.java:293-296): private;
# both settings puts as a descriptor list in Java order.
static func source_universe_save_state(seconds: int, turn: int) -> Dictionary:
	return {"settings_puts": [["utimei", seconds], ["turn", turn]]}


# Universe.load() (N2777): Frame: private; settings getInt
# utimei then turn descriptors in Java order, values
# assigned to seconds/turn.
static func source_universe_load_state(settings_utimei: int, settings_turn: int) -> Dictionary:
	return {"ops": [["settings_get_int", "utimei"], ["settings_get_int", "turn"]], "seconds": settings_utimei, "turn": settings_turn}
