extends RefCounted
class_name SourcePlanetGeneratorState

# PlanetGenerator.generateSector(Sector) (N2830,
# PlanetGenerator.java:30-32): empty base hook.
# Sector identity passthrough (null included),
# ops always a fresh empty Array. Before
# onSectorCaptured (Java 34) in Java order.
static func source_planet_generator_generate_sector_state(sector: Variant) -> Dictionary:
	return {"ops": [], "sector": sector}

# PlanetGenerator.onSectorCaptured(Sector) (N2767,
# PlanetGenerator.java:34-36): empty base hook.
# Sector identity passthrough (null included),
# ops always a fresh empty Array. Before
# beforeSaveWrite (Java 42) in Java order.
static func source_planet_generator_on_sector_captured_state(sector: Variant) -> Dictionary:
	return {"ops": [], "sector": sector}

# PlanetGenerator.beforeSaveWrite(Sector) (N2757, PlanetGenerator.java:42-44):
# Empty base-class hook. Frame: sector identity
# passthrough (null included), ops always a fresh
# empty Array. Before getLockedText (Java 46) in
# Java order -- now the first function in this
# file (the getLockedText header note is stale).
static func source_planet_generator_before_save_write_state(sector: Variant) -> Dictionary:
	return {"ops": [], "sector": sector}

# PlanetGenerator.getLockedText(Sector, StringBuilder) (N2657, PlanetGenerator.java:46-47):
#     public void getLockedText(Sector hovered, StringBuilder out){
#         out.append("[gray]").append(Iconc.lock).append(" ").append(Core.bundle.get("locked"));
#     }
# VOID in Java -- GD returns the built string.
# The frame carries the lock icon (Iconc.lock)
# and the bundle "locked" string precomputed;
# GD only concatenates "[gray]" + icon + " " +
# text. Before allowLanding (Java 55) in Java
# order -- the first function in this file.
static func source_planet_generator_get_locked_text_state(lock_icon: String, locked_text: String) -> Dictionary:
	return {"locked_text": "[gray]" + lock_icon + " " + locked_text}

# PlanetGenerator.getLockedIcon(Sector)
# (N2794, PlanetGenerator.java:50-52):
# null only when preset is null and the
# planet disallows numbered launches;
# otherwise the large lock icon token.
# After getLockedText (46), before
# allowLanding (55) in Java order.
static func source_planet_generator_get_locked_icon_state(preset_present: bool, allow_launch_to_numbered: bool, lock_icon: Variant) -> Dictionary:
	return {"icon": null if (not preset_present and not allow_launch_to_numbered) else lock_icon}


# PlanetGenerator.allowLanding(Sector) (N2629, PlanetGenerator.java:55-56):
#     public boolean allowLanding(Sector sector){
#         return sector.planet.allowLaunchToNumbered && (sector.hasBase() || sector.near().contains(Sector::hasBase));
#     }
# A pure AND/OR over three precomputed bools:
# the planet allows numbered launches, and the
# sector either has a base or has a neighbour
# with a base. The frame carries
# sector.planet.allowLaunchToNumbered
# (Planet.java:137) as allow_launch_to_numbered
# and the live sector state as has_base and
# any_near_has_base -- never the live Sector or
# Planet, and Sector.hasBase is NOT ported here
# (live, draft C8-28 §4). Fourth of the seven
# N2629 bundled methods, the first function in
# this file -- allowLanding (Java 55) sits
# before allowAcceleratorLanding (Java 98).
# TRAP (AND/OR shape): the flag must hold AND
# at least one base must exist.
static func source_planet_generator_allow_landing_state(allow_launch_to_numbered: bool, has_base: bool, any_near_has_base: bool) -> Dictionary:
	return {"allow_landing": allow_launch_to_numbered and (has_base or any_near_has_base)}

# Shared frame helpers for the N2710 findLaunchCandidate pair.
# A sector descriptor is {id, has_base, is_attacked, items,
# dst, dst2, best_core_type_size, is_being_played,
# any_default_team_core_size_ge_4}; items maps item name to
# amount held. dst / dst2 are the precomputed
# tile.v.dst(destination.tile.v) / dst2 values. The
# allowNumberedLaunch check reuses the N2645 sibling model
# instead of re-deriving its body.
static func _find_launch_sector_by_id(sectors: Array, sector_id: int) -> Dictionary:
	for sector in sectors:
		if int(sector.get("id", -1)) == sector_id:
			return sector
	return {}

static func _find_launch_items_has(items: Dictionary, required: Dictionary) -> bool:
	for item in required:
		if int(items.get(item, 0)) < int(required[item]):
			return false
	return true

static func _find_launch_allow_numbered(sector: Dictionary) -> bool:
	return bool(source_serpulo_planet_generator_allow_numbered_launch_state(bool(sector.get("has_base", false)), bool(sector.get("is_attacked", false)), int(sector.get("best_core_type_size", 0)), bool(sector.get("is_being_played", false)), bool(sector.get("any_default_team_core_size_ge_4", false))).get("allow_numbered_launch", false))

# PlanetGenerator.findLaunchCandidate(Sector, Sector) (N2710, PlanetGenerator.java:59-94):
# Frame: destination {id, planet, preset_present,
# require_unlock, allow_launch_loadout, near_ids} with
# allowLaunchLoadout() (Sector.java:97-98) precomputed;
# selected {present, id, planet, has_base, is_attacked,
# items, ...} where present=false models the null Sector;
# sectors is destination.planet.sectors in Java order;
# loadout is the precomputed rules.loadout stack list
# {item, amount, on_planet} with Item.isOnPlanet
# precomputed per stack (the JsonIO rules() callee result,
# never ported here). tmpItems is rebuilt per call:
# off-planet stacks are dropped and duplicate stacks
# accumulate (ItemSeq.add). Seq.min(filter, Floatf) uses
# val <= min, so the LAST sector wins a distance tie; the
# loadout branch ranks by dst, the preset fallback by
# dst2. near().contains(null) is always false (identity
# scan), so a null launchSector never short-circuits.
# Nullable result rides the Dictionary envelope as
# has_launch_sector + launch_sector_id (-1 when null).
# After allowLanding (Java 55), before
# allowAcceleratorLanding (Java 98) in Java order.
static func source_planet_generator_find_launch_candidate_state(destination: Dictionary, selected: Dictionary, sectors: Array, loadout: Array) -> Dictionary:
	var near_ids: Array = destination.get("near_ids", [])
	if not bool(destination.get("allow_launch_loadout", false)) and bool(destination.get("preset_present", false)):
		var required: Dictionary = {}
		for stack in loadout:
			if bool(stack.get("on_planet", false)):
				var item: String = str(stack.get("item", ""))
				required[item] = int(required.get(item, 0)) + int(stack.get("amount", 0))
		if bool(selected.get("present", false)) and str(selected.get("planet", "")) == str(destination.get("planet", "")) and bool(selected.get("has_base", false)) and _find_launch_items_has(selected.get("items", {}), required) and not bool(selected.get("is_attacked", false)):
			return {"has_launch_sector": true, "launch_sector_id": int(selected.get("id", -1))}
		var best_id: int = -1
		var best_dst: float = 3.4028234663852886e38
		for sector in sectors:
			if bool(sector.get("has_base", false)) and not bool(sector.get("is_attacked", false)) and _find_launch_items_has(sector.get("items", {}), required):
				var dst: float = float(sector.get("dst", 0.0))
				if dst <= best_dst:
					best_id = int(sector.get("id", -1))
					best_dst = dst
		return {"has_launch_sector": best_id != -1, "launch_sector_id": best_id}
	var has_launch_sector: bool = bool(selected.get("present", false)) and str(selected.get("planet", "")) == str(destination.get("planet", "")) and bool(selected.get("has_base", false)) and not bool(selected.get("is_attacked", false))
	var launch_sector_id: int = int(selected.get("id", -1)) if has_launch_sector else -1
	if has_launch_sector and near_ids.has(launch_sector_id):
		return {"has_launch_sector": true, "launch_sector_id": launch_sector_id}
	var launch_from_id: int = launch_sector_id
	if not has_launch_sector or not bool(destination.get("preset_present", false)):
		launch_from_id = -1
		for near_id in near_ids:
			var near_sector: Dictionary = _find_launch_sector_by_id(sectors, int(near_id))
			if not near_sector.is_empty() and bool(near_sector.get("has_base", false)) and not bool(near_sector.get("is_attacked", false)):
				launch_from_id = int(near_id)
				break
		if launch_from_id == -1 and bool(destination.get("preset_present", false)):
			if has_launch_sector:
				return {"has_launch_sector": true, "launch_sector_id": launch_sector_id}
			var best_dst2: float = 3.4028234663852886e38
			for sector in sectors:
				if bool(sector.get("has_base", false)) and not bool(sector.get("is_attacked", false)):
					var dst2: float = float(sector.get("dst2", 0.0))
					if dst2 <= best_dst2:
						launch_from_id = int(sector.get("id", -1))
						best_dst2 = dst2
	return {"has_launch_sector": launch_from_id != -1, "launch_sector_id": launch_from_id}

# PlanetGenerator.allowAcceleratorLanding(Sector) (N2593, PlanetGenerator.java:98-100):
#     public boolean allowAcceleratorLanding(Sector sector){
#         return sector.planet.allowLaunchToNumbered;
#     }
# A field passthrough: the frame carries the
# planet flag allowLaunchToNumbered
# (Planet.java:137) as a precomputed bool --
# never the live Sector or Planet. This is the
# second function in this file -- the
# PlanetGenerator home (draft C8-23 §3); later
# PlanetGenerator slices (subclass generator
# constants, BACKUP-D) append after the base
# trio in Java order.
static func source_planet_generator_allow_accelerator_landing_state(allow_launch_to_numbered: bool) -> Dictionary:
	return {"allow_accelerator_landing": allow_launch_to_numbered}

# PlanetGenerator.addWeather(Sector, Rules) (N2729,
# PlanetGenerator.java:102-159): terrain-driven
# weather selection. Frame: tile descriptor list
# {darkness, floor, floor_item, overlay,
# overlay_item, liquid, block_is_static}
# precomputed (world.getDarkness and the live
# Tile/Block/Liquid graph are not ported); floor
# and overlay carry block names, the item and
# liquid fields carry content names or null.
# Tiles with darkness >= 3 are skipped whole;
# content collects floor/overlay item drops and
# floor liquid even under a static block, while
# the floor counter only increments for
# non-static blocks (overlay counted unless it
# is the air block). Entries sort by count
# descending and drop counts below 30; the Java
# counter is a hash map, so its tie order is
# unspecified -- the frame pins first-seen order
# with a stable sort. Only the top surviving
# floor name drives the flags: ice/snow substring
# means snow (the Weathers.snow content name is
# "snowing"), water content without snow and
# without a sand substring on top means rain
# plus fog, top floor exactly the sand block
# means sandstorm, spore/moss/tainted substring
# means sporestorm. The previous weather list
# is cleared first, so the result weather list
# is fresh; the input list is not mutated.
static func source_planet_generator_add_weather_state(tiles: Array, current_weather: Array, air_block: String, sand_block: String, water_liquid: String) -> Dictionary:
	var content: Array = []
	var counted_names: Array = []
	var counted_values: Array = []
	for tile in tiles:
		if int(tile.get("darkness", 0)) >= 3:
			continue
		var floor_item: Variant = tile.get("floor_item")
		if floor_item != null and not content.has(floor_item):
			content.append(floor_item)
		var overlay_item: Variant = tile.get("overlay_item")
		if overlay_item != null and not content.has(overlay_item):
			content.append(overlay_item)
		var liquid: Variant = tile.get("liquid")
		if liquid != null and not content.has(liquid):
			content.append(liquid)
		if not bool(tile.get("block_is_static", false)):
			var floor_name: String = str(tile.get("floor", ""))
			var floor_index: int = counted_names.find(floor_name)
			if floor_index < 0:
				counted_names.append(floor_name)
				counted_values.append(1)
			else:
				counted_values[floor_index] = int(counted_values[floor_index]) + 1
			var overlay_name: String = str(tile.get("overlay", ""))
			if overlay_name != air_block:
				var overlay_index: int = counted_names.find(overlay_name)
				if overlay_index < 0:
					counted_names.append(overlay_name)
					counted_values.append(1)
				else:
					counted_values[overlay_index] = int(counted_values[overlay_index]) + 1
	var order: Array = []
	for i in range(counted_names.size()):
		order.append(i)
	for i in range(1, order.size()):
		var j: int = i
		while j > 0 and int(counted_values[order[j - 1]]) < int(counted_values[order[j]]):
			var swap: Variant = order[j - 1]
			order[j - 1] = order[j]
			order[j] = swap
			j -= 1
	var floors: Array = []
	for index in order:
		if int(counted_values[index]) >= 30:
			floors.append(counted_names[index])
	var top: String = str(floors[0]) if not floors.is_empty() else ""
	var has_snow: bool = not floors.is_empty() and (top.contains("ice") or top.contains("snow"))
	var has_rain: bool = not floors.is_empty() and not has_snow and content.has(water_liquid) and not top.contains("sand")
	var has_desert: bool = not floors.is_empty() and not has_snow and not has_rain and top == sand_block
	var has_spores: bool = not floors.is_empty() and (top.contains("spore") or top.contains("moss") or top.contains("tainted"))
	var weather: Array = []
	if has_snow:
		weather.append("snowing")
	if has_rain:
		weather.append("rain")
		weather.append("fog")
	if has_desert:
		weather.append("sandstorm")
	if has_spores:
		weather.append("sporestorm")
	return {"weather": weather, "floors": floors, "has_snow": has_snow, "has_rain": has_rain, "has_desert": has_desert, "has_spores": has_spores}

# BlankPlanetGenerator.addWeather(Sector, Rules)
# (N2729, BlankPlanetGenerator.java:10-13): the
# override body is empty, so the rules weather
# list passes through untouched -- no clear, no
# entries added, same list identity. Register
# records the empty body explicitly; the decl
# line is shared with the base method above in
# this same slice.
static func source_blank_planet_generator_add_weather_state(weather: Array) -> Dictionary:
	return {"weather": weather}

# PlanetGenerator.noise(float, float,
# double, double, double, double)
# (N2794, PlanetGenerator.java:167-170):
# project then Simplex.noise3d seed 0
# with 1f / scl, scaled by (float)mag;
# projected point and noise result are
# precomputed descriptor values. Before
# getSizeScl (173) in Java order.
static func source_planet_generator_noise_state(x: float, y: float, octaves: float, falloff: float, scl: float, mag: float, projected: Vector3, noise_result: float) -> Dictionary:
	var value: float = PackedFloat32Array([noise_result * PackedFloat32Array([mag])[0]])[0]
	return {"value": value, "ops": [["project", x, y], ["simplex_noise3d", 0, octaves, falloff, 1.0 / scl, projected.x, projected.y, projected.z]]}


# PlanetGenerator.getSizeScl() (N2593, PlanetGenerator.java:173-175):
#     public float getSizeScl(){
#         return 3200;
#     }
# A trivial-default constant: the Java int
# literal 3200 becomes the GD float 3200.0.
# The frame carries no state -- the function
# takes no params (the N2486 zero-param
# precedent). This is the second function in
# this file -- the PlanetGenerator home (draft
# C8-23 §3); later PlanetGenerator slices
# append after the base trio in Java order.
static func source_planet_generator_get_size_scl_state() -> Dictionary:
	return {"size_scl": 3200.0}

# PlanetGenerator.getSectorSize(Sector) (N2593, PlanetGenerator.java:177-180):
#     public int getSectorSize(Sector sector){
#         int res = (int)(sector.rect.radius * getSizeScl());
#         return res % 2 == 0 ? res : res + 1;
#     }
# Int math on two precomputed floats: the
# sector rect radius (Sector.java:287) and the
# size scale (the precomputed value of the
# virtual getSizeScl() -- subclass overrides
# return other values, so this function does
# NOT call the GD getSizeScl function). The
# Java `(int)` cast truncates toward zero; GD
# `int()` has the same semantics for the
# non-negative radii in frame. GDScript uses
# the lazy ternary `x if cond else y` (the
# C-style `cond ? a : b` is not valid GDScript).
# This is the third function in this file --
# the PlanetGenerator home (draft C8-23 §3);
# later PlanetGenerator slices append after
# the base trio in Java order.
static func source_planet_generator_get_sector_size_state(sector_rect_radius: float, size_scl: float) -> Dictionary:
	var res: int = int(sector_rect_radius * size_scl)
	return {"sector_size": res if res % 2 == 0 else res + 1}

# PlanetGenerator.generate(Tiles, Sector,
# WorldParams) (N2922, PlanetGenerator.java:
# 182-202): descriptor frame. Assignment order
# is semantics: tiles, seed (params offset plus
# base, int wrap), sector, width, height, then
# rand reseeded from sector id plus offset plus
# base recomputed (not the seed field). Null
# params explodes reading the offset after tiles
# was assigned; null tiles explodes reading its
# width after tiles/seed/sector assigned; null
# sector explodes reading its id after width and
# height assigned. The row loop reuses one gen
# reset to stone/air/air per cell, projects the
# normalized float coordinates through the
# sector rect shared result, dispatches the
# virtual per-cell hook as a callee result, then
# sets the tile with floor, overlay, block in
# that order. A hook throw keeps earlier cells
# and skips the unconditional final two-arg
# generate call; zero or negative dims run no
# cells but still call it. Last PlanetGenerator
# function in Java order, before Asteroid.
static func source_planet_generator_generate_tiles_state(tiles_null: bool, tiles_token: Variant, tiles_width: int, tiles_height: int, sec_null: bool, sec_token: Variant, sec_id: int, rect_null: bool, params_null: bool, params_seed_offset: int, base_seed: int, tiles_before: Variant, seed_before: int, sector_before: Variant, width_before: int, height_before: int, rect_project_results: Array, gen_tile_results: Array, final_generate_throws: bool) -> Dictionary:
	var tiles_after: Variant = tiles_before
	var seed_after: int = seed_before
	var sector_after: Variant = sector_before
	var width_after: int = width_before
	var height_after: int = height_before
	var rand_seed: Variant = null
	var ops: Array = []
	var cells: Array = []
	var final_shared_position: Variant = null
	var final_generate_called: bool = false
	var thrown_error: Variant = null
	var thrown_stage: Variant = null
	tiles_after = null if tiles_null else tiles_token
	ops.append(["assign_tiles", tiles_after])
	if params_null:
		thrown_error = "NullPointerException"
		thrown_stage = "params_seed_offset"
	else:
		seed_after = wrapi(params_seed_offset + base_seed, -2147483648, 2147483648)
		ops.append(["assign_seed", seed_after])
		sector_after = null if sec_null else sec_token
		ops.append(["assign_sector", sector_after])
		if tiles_null:
			thrown_error = "NullPointerException"
			thrown_stage = "tiles_width"
		else:
			width_after = tiles_width
			ops.append(["assign_width", width_after])
			height_after = tiles_height
			ops.append(["assign_height", height_after])
			if sec_null:
				thrown_error = "NullPointerException"
				thrown_stage = "sec_id"
			else:
				rand_seed = wrapi(sec_id + params_seed_offset + base_seed, -2147483648, 2147483648)
				ops.append(["rand_set_seed", rand_seed])
				var cell_index: int = 0
				var stopped: bool = false
				for y in range(maxi(height_after, 0)):
					if stopped:
						break
					for x in range(maxi(width_after, 0)):
						ops.append(["gen_reset", x, y])
						if rect_null:
							thrown_error = "NullPointerException"
							thrown_stage = "sector_rect_project"
							stopped = true
							break
						var nx: float = PackedFloat32Array([float(x) / float(tiles_width)])[0]
						var ny: float = PackedFloat32Array([float(y) / float(tiles_height)])[0]
						ops.append(["rect_project", nx, ny])
						var position: Variant = rect_project_results[cell_index] if cell_index < rect_project_results.size() else Vector3.ZERO
						final_shared_position = position
						ops.append(["gen_tile", x, y, position])
						var gen_result: Dictionary = gen_tile_results[cell_index] if cell_index < gen_tile_results.size() else {}
						cell_index += 1
						if gen_result.get("throws", false) == true:
							thrown_error = "GenTileThrow"
							thrown_stage = "gen_tile"
							stopped = true
							break
						var floor_name: Variant = gen_result.get("floor", "stone")
						var overlay_name: Variant = gen_result.get("overlay", "air")
						var block_name: Variant = gen_result.get("block", "air")
						ops.append(["tiles_set", x, y, floor_name, overlay_name, block_name])
						cells.append({"x": x, "y": y, "position": position, "floor": floor_name, "overlay": overlay_name, "block": block_name})
				if not stopped:
					final_generate_called = true
					ops.append(["generate_tiles_params", tiles_after])
					if final_generate_throws:
						thrown_error = "GenerateThrow"
						thrown_stage = "generate_tiles_params"
	return {"tiles_after": tiles_after, "seed_after": seed_after, "sector_after": sector_after, "width_after": width_after, "height_after": height_after, "rand_seed": rand_seed, "ops": ops, "cells": cells, "final_shared_position": final_shared_position, "final_generate_called": final_generate_called, "thrown_error": thrown_error, "thrown_stage": thrown_stage}

# AsteroidGenerator.asteroid(int, int, int) (N2831,
# AsteroidGenerator.java:31-47): floor chance chain
# short-circuits in Java order; cell noise values
# precomputed, dst/radius + noise*mag < thresh
# strict float32, out-of-bounds never evaluated.
static func source_asteroid_generator_asteroid_state(ax: int, ay: int, radius: int, chance_results: Array, cells: Array, mag: float, thresh: float) -> Dictionary:
	var floors: Array = ["ice", "carbon-stone", "beryllic-stone", "ferric-stone"]
	var floor_name: String = "stone"
	var chance_evaluated: int = 0
	for i in range(mini(chance_results.size(), 4)):
		chance_evaluated += 1
		if chance_results[i]:
			floor_name = floors[i]
			break
	if chance_results.size() < 4 and floor_name == "stone":
		chance_evaluated = chance_results.size()
	var ops: Array = []
	for cell in cells:
		if cell.get("in_bounds"):
			var dst: float = sqrt(float((int(cell.get("x")) - ax) * (int(cell.get("x")) - ax) + (int(cell.get("y")) - ay) * (int(cell.get("y")) - ay)))
			var value: float = PackedFloat32Array([dst / float(radius) + float(cell.get("noise")) * PackedFloat32Array([mag])[0]])[0]
			if value < PackedFloat32Array([thresh])[0]:
				ops.append(["set_floor", cell.get("x"), cell.get("y"), floor_name])
	return {"floor": floor_name, "chance_evaluated": chance_evaluated, "ops": ops, "set_count": ops.size()}


# AsteroidGenerator.generate (N2833,
# AsteroidGenerator.java:50-154): seed from planet
# id, center/main/small asteroid legs, pass and ore
# descriptor ops in Java order, spawn overlay from
# the d8edge corner table, rules assignments.
static func source_asteroid_generator_generate_state(planet_id: int, width: int, height: int, min: int, max: int, center_radius: int, asteroids: Array, small_asteroids: Array, spawn_side: int, sector_planet: Variant, waves_result: Variant, lead_scale: float, copper_scale: float, thorium_scl: float, graphite_scale: float, beryllium_scale: float) -> Dictionary:
	var sx: int = width / 2
	var sy: int = height / 2
	var ops: Array = [["set_floor_all", "empty"], ["asteroid", sx, sy, center_radius], ["random", min, max]]
	for a in asteroids:
		ops.append(["asteroid", a[0], a[1], a[2]])
	ops.append(["random", min, max])
	for a in small_asteroids:
		ops.append(["asteroid", a[0], a[1], a[2]])
	ops.append(["pass", "ridged_stone"])
	ops.append(["pass", "walls_inside"])
	ops.append(["pass", "craters"])
	ops.append(["decoration", 0.017])
	ops.append(["ore_around", "ore-lead", "stone-wall", 3, 70.0, 0.6 * lead_scale])
	ops.append(["ore", "ore-copper", "ferric-stone", 5.0, 0.8 * copper_scale])
	ops.append(["ore", "ore-thorium", "beryllic-stone", 4.0, 0.9 * thorium_scl])
	ops.append(["ore", "ore-thorium", "carbon-stone", 4.0, 0.9 * thorium_scl])
	ops.append(["wall_ore", "carbon-wall", "graphitic-wall", 35.0, 0.57 * graphite_scale])
	ops.append(["wall_ore", "beryllic-stone-wall", "wall-ore-beryllium", 50.0, 0.62 * beryllium_scale])
	ops.append(["pass", "titanium"])
	var edges: Array = [[1, 1], [-1, 1], [-1, -1], [1, -1]]
	var size_offset: int = width / 2 - 1
	var spawn_x: int = size_offset * edges[spawn_side][0] + width / 2
	var spawn_y: int = size_offset * edges[spawn_side][1] + height / 2
	ops.append(["random", 3])
	ops.append(["set_overlay", spawn_x, spawn_y, "spawn"])
	ops.append(["place_launch_loadout", sx, sy])
	ops.append(["waves_generate", 0.5, false, true, false])
	var background: Dictionary = {"planet": sector_planet, "zoom": 1.0, "cam_pos": Vector3(1.2388899, 1.6047299, 2.4758825)}
	return {"seed": planet_id, "sx": sx, "sy": sy, "spawn_x": spawn_x, "spawn_y": spawn_y, "planet_background": background, "drag_multiplier": 0.7, "border_darkness": false, "waves": true, "hide_spawns": false, "spawns": waves_result, "ops": ops}

# AsteroidGenerator.getSectorSize(Sector) (N2594, AsteroidGenerator.java:157-159):
#     public int getSectorSize(Sector sector){
#         return 500;
#     }
# A trivial-default constant: the sector size
# of an asteroid is always 500. The function
# takes no params (the N2486 zero-param
# precedent). This is the fourth function in
# this file -- the first of the N2594 subclass
# generator constants (draft C8-23 §4), placed
# after the N2593 base trio in alphabetical
# class order (AsteroidGenerator first).
# AsteroidGenerator extends BlankPlanetGenerator
# (AsteroidGenerator.java:16), which itself
# extends PlanetGenerator
# (BlankPlanetGenerator.java:8).
static func source_asteroid_generator_get_sector_size_state() -> Dictionary:
	return {"sector_size": 500}

# ErekirPlanetGenerator.getHeight (N2787,
# ErekirPlanetGenerator.java:37-39): pow/mult
# arithmetic in GD from the precomputed raw
# height. Before getColor (Java 42).
static func source_erekir_planet_generator_get_height_state(raw_height: float, height_pow: float, height_mult: float) -> Dictionary:
	return {"height": pow(raw_height, height_pow) * height_mult}

# ErekirPlanetGenerator.getColor (N2787,
# ErekirPlanetGenerator.java:42-49): the
# crystalline swap runs before the map color
# and albedo read; alpha is 1 - albedo.
static func source_erekir_planet_generator_get_color_state(block: String, map_color: Color, albedo: float, crystal_map_color: Color, crystal_albedo: float) -> Dictionary:
	var swapped: bool = block == "crystalline-stone"
	var effective_block: String = "crystal-floor" if swapped else block
	var effective_color: Color = crystal_map_color if swapped else map_color
	var effective_albedo: float = crystal_albedo if swapped else albedo
	return {"block": effective_block, "color": Color(effective_color.r, effective_color.g, effective_color.b, 1.0 - effective_albedo), "swapped": swapped}

# ErekirPlanetGenerator.getSizeScl() (N2594, ErekirPlanetGenerator.java:52-54):
#     public float getSizeScl(){
#         return 2000 * 1.07f * 6f / 5f;
#     }
# A trivial-default constant: the float32 chain
# 2000 * 1.07f * 6f / 5f evaluates to exactly
# 2568.0 (verified with struct.pack -- only the
# final value is pinned, never the
# intermediates, draft C8-23 §4 trap (3)). The
# function takes no params (the N2486 zero-param
# precedent). This is the fifth function in this
# file -- the second N2594 constant, after
# AsteroidGenerator in alphabetical class order.
static func source_erekir_planet_generator_get_size_scl_state() -> Dictionary:
	return {"size_scl": 2568.0}

# ErekirPlanetGenerator.rawHeight (N2787,
# ErekirPlanetGenerator.java:56-58): noise
# descriptor; GD computes the inverse scale
# and per-component offsets.
static func source_erekir_planet_generator_raw_height_state(seed: int, octaves: float, persistence: float, height_scl: float, position: Vector3, noise_result: float) -> Dictionary:
	return {"height": noise_result, "ops": [["simplex_noise3d", seed, octaves, persistence, 1.0 / height_scl, 10.0 + position.x, 10.0 + position.y, 10.0 + position.z]]}

# ErekirPlanetGenerator.rawTemp (N2787,
# ErekirPlanetGenerator.java:60-62): distance
# to the pole times 2.2 minus precomputed
# noise times 2.9, literal noise params.
static func source_erekir_planet_generator_raw_temp_state(seed: int, position: Vector3, noise_result: float) -> Dictionary:
	var temp: float = position.distance_to(Vector3(0, 0, 1)) * 2.2 - noise_result * 2.9
	return {"temp": temp, "ops": [["simplex_noise3d", seed, 8, 0.54, 1.4, 10.0 + position.x, 10.0 + position.y, 10.0 + position.z]]}

# ErekirPlanetGenerator.getBlock (N2806,
# ErekirPlanetGenerator.java:64-101): terrain
# index from scaled clamped height, crystalline
# early return, carbon floor gate, arkyic leg
# short-circuit, red/regolith override last.
# Before genTile (Java 104) in Java order.
static func source_erekir_planet_generator_get_block_state(seed: int, position: Vector3, ice: float, raw_height: float, ridged_crystal: float, ridged_ark: float, terrain: Array, crystal_seed: int, crystal_oct: int, crystal_scl: float, crystal_mag: float, ark_seed: int, ark_oct: int, ark_scl: float, ark_thresh: float, red_thresh: float, no_ark_thresh: float) -> Dictionary:
	var height: float = NAN if is_nan(raw_height * 1.2) else clampf(raw_height * 1.2, 0.0, 1.0)
	var index: int = clampi(0 if is_nan(height * terrain.size()) else int(height * terrain.size()), 0, terrain.size() - 1)
	var result: String = terrain[index]
	var ops: Array = [["raw_temp", position], ["raw_height", position], ["ridged_noise3d", seed + crystal_seed, position.x + 4.0, position.y + 8.0, position.z + 1.0, crystal_oct, crystal_scl]]
	var ark_checked: bool = false
	if ice < 0.3 + absf(ridged_crystal) * crystal_mag:
		return {"block": "crystalline-stone", "height": height, "index": index, "ark_checked": ark_checked, "ops": ops}
	if ice < 0.6 and (result == "rhyolite" or result == "yellow-stone" or result == "regolith"):
		return {"block": "carbon-stone", "height": height, "index": index, "ark_checked": ark_checked, "ops": ops}
	ark_checked = ice < red_thresh - no_ark_thresh
	if ark_checked:
		ops.append(["ridged_noise3d", seed + ark_seed, position.x + 2.0, position.y + 8.0, position.z + 1.0, ark_oct, ark_scl])
		if ridged_ark > ark_thresh:
			result = "beryllic-stone"
	if ice > red_thresh:
		result = "red-stone"
	elif ice > red_thresh - 0.4:
		result = "regolith"
	return {"block": result, "height": height, "index": index, "ark_checked": ark_checked, "ops": ops}

# ErekirPlanetGenerator.genTile (N2805,
# ErekirPlanetGenerator.java:104-121): floor
# from getBlock descriptor, rhyolite crater
# chance short-circuit, wall of final floor,
# ridged air strict, carbon floor override
# after the wall read (wall not recomputed).
static func source_erekir_planet_generator_gen_tile_state(seed: int, position: Vector3, block: String, floor_wall: String, crater_wall: String, chance_result: bool, air_thresh: float, air_scl: float, ridged_air: float, ridged_carbon: float) -> Dictionary:
	var floor: String = block
	var chance_checked: bool = floor == "rhyolite"
	var ops: Array = [["get_block", position]]
	if chance_checked:
		ops.append(["chance", 0.01])
		if chance_result:
			floor = "rhyolite-crater"
	var tile_block: String = crater_wall if floor == "rhyolite-crater" else floor_wall
	ops.append(["ridged_noise3d", seed + 1, position.x, position.y, position.z, 2, air_scl])
	if ridged_air > air_thresh:
		tile_block = "air"
	ops.append(["ridged_noise3d", seed + 2, position.x, position.y + 4.0, position.z, 3, 6.0])
	if ridged_carbon > 0.6:
		floor = "carbon-stone"
	return {"floor": floor, "block": tile_block, "chance_checked": chance_checked, "ops": ops}

# ErekirPlanetGenerator.generate (N2835,
# ErekirPlanetGenerator.java:124-433, SLOT-C7
# part 2): noise/chance-value descriptor;
# noise/Rand values precomputed, tile passes
# as descriptor results, ops in Java order.
static func source_erekir_generate_state(width: int, height: int, temp: float, hot_tiles: Array, regolith_tiles: Array, angle: float, ark_tiles: Array, detail_tiles: Array, ore_tiles: Array, vent_tiles: Array, min_vents: int, retry_rounds: Array, default_env: int) -> Dictionary:
	var ops: Array = []
	var hot_pass: bool = temp > 0.7
	var hot_results: Array = []
	if hot_pass:
		ops.append(["hot_pass"])
		for tile in hot_tiles:
			var floor: String = tile.get("floor")
			var ore: String = tile.get("ore")
			var evaluated: bool = floor != "red-ice"
			if evaluated:
				var noise: float = tile.get("noise")
				if noise > 0.62:
					floor = "slag" if noise > 0.635 else "yellow-stone"
					ore = "air"
				if noise > 0.55 and floor == "beryllic-stone":
					floor = "yellow-stone"
			hot_results.append({"floor": floor, "ore": ore, "noise_evaluated": evaluated})
	ops.append(["cells", 4])
	ops.append(["regolith_pass"])
	var regolith_results: Array = []
	for tile in regolith_tiles:
		var block: String = tile.get("block")
		var evaluated: bool = tile.get("floor") == "regolith"
		if evaluated and tile.get("noise") > 0.59:
			block = "regolith-wall"
		regolith_results.append({"block": block, "noise_evaluated": evaluated})
	var length: float = PackedFloat32Array([float(width) / 2.6])[0]
	var rad: float = deg_to_rad(angle)
	var trns: Array = [PackedFloat32Array([cos(rad) * length])[0], PackedFloat32Array([sin(rad) * length])[0]]
	var spawn: Array = [int(trns[0] + float(width) / 2.0), int(trns[1] + float(height) / 2.0)]
	var end: Array = [int(-trns[0] + float(width) / 2.0), int(-trns[1] + float(height) / 2.0)]
	var maxd: float = PackedFloat32Array([sqrt(pow(float(width) / 2.0, 2.0) + pow(float(height) / 2.0, 2.0))])[0]
	ops.append(["erase", spawn[0], spawn[1], 15])
	ops.append(["brush_pathfind", spawn.duplicate(), end.duplicate(), 9, maxd])
	ops.append(["erase", end[0], end[1], 15])
	ops.append(["ark_pass"])
	var ark_results: Array = []
	for tile in ark_tiles:
		var floor: String = tile.get("floor")
		var band_evaluated: bool = floor == "beryllic-stone"
		var liq_evaluated: bool = false
		if band_evaluated:
			if absf(PackedFloat32Array([tile.get("band_noise") - 0.5])[0]) < 0.09:
				floor = "arkyic-stone"
			if not tile.get("near_wall"):
				liq_evaluated = true
				if tile.get("liq_noise") > 0.64:
					floor = "arkycite-floor"
		ark_results.append({"floor": floor, "band_evaluated": band_evaluated, "liq_evaluated": liq_evaluated})
	ops.append(["median", 2, 0.6, "arkycite-floor"])
	ops.append(["blend", "arkycite-floor", "arkyic-stone", 4])
	ops.append(["blend", "slag", "yellow-stone-plates", 4])
	ops.append(["distort", 10.0, 12.0])
	ops.append(["distort", 5.0, 7.0])
	ops.append(["median", 2, 0.6, "arkycite-floor"])
	ops.append(["median", 3, 0.6, "slag"])
	ops.append(["detail_pass"])
	var detail_results: Array = []
	for tile in detail_tiles:
		var floor: String = tile.get("floor")
		var block: String = tile.get("block")
		if tile.get("rough_noise") < 0.41 and floor == "rhyolite":
			floor = "rough-rhyolite"
		var within_radius: float = PackedFloat32Array([30.0 + tile.get("slag_noise")])[0]
		if floor == "slag" and tile.get("dist_to_spawn") < within_radius:
			floor = "yellow-stone-plates"
		if (floor == "arkycite-floor" or floor == "arkyic-stone") and tile.get("block_static"):
			block = "arkyic-wall"
		if tile.get("darkness_max") > 0.0:
			block = tile.get("floor_wall")
			if block == "air":
				block = "yellow-stone-wall"
		if floor == "yellow-stone-plates" and tile.get("yellow_noise") > 0.44:
			floor = "yellow-stone"
		if floor == "red-stone" and tile.get("red_noise") > 0.63:
			floor = "dense-red-stone"
		detail_results.append({"floor": floor, "block": block, "within_radius": within_radius})
	ops.append(["inverse_flood_fill", spawn.duplicate()])
	ops.append(["blend", "red-stone-wall", "dense-red-stone", 4])
	ops.append(["erase", end[0], end[1], 6])
	ops.append(["spawn_overlay", end.duplicate()])
	ops.append(["ore_pass"])
	var ore_results: Array = []
	for tile in ore_tiles:
		var floor: String = tile.get("floor")
		var block: String = tile.get("block")
		var ore: String = tile.get("ore")
		if block != "air":
			if tile.get("near_air"):
				if block == "carbon-wall" and tile.get("graphitic_noise") > 0.52:
					block = "graphitic-wall"
				elif block != "carbon-wall" and tile.get("beryllium_noise") > 0.665:
					ore = "wall-ore-beryllium"
		elif not tile.get("near_wall"):
			if tile.get("tungsten_noise") > 0.76:
				ore = "ore-tungsten"
			if tile.get("crystal_thorium_noise") < 0.27 and floor == "crystalline-stone":
				ore = "ore-crystal-thorium"
		if tile.get("crystal_floor_noise") < 0.44 and floor == "crystalline-stone":
			floor = "crystal-floor"
		var cluster_checked: bool = block == "air" and (floor == "crystalline-stone" or floor == "crystal-floor")
		if cluster_checked and tile.get("cluster_chance") and tile.get("near_wall") and not tile.get("near_cluster") and not tile.get("near_vibrant"):
			block = "vibrant-crystal-cluster" if floor == "crystal-floor" else "crystal-cluster"
			ore = "air"
		var orbs_checked: bool = block == "arkyic-wall"
		if orbs_checked and tile.get("orbs_chance") and tile.get("near_air") and not tile.get("near_orbs"):
			block = "crystal-orbs"
			ore = "air"
		var blocks_checked: bool = block == "regolith-wall"
		if blocks_checked and tile.get("blocks_chance") and tile.get("near_air") and not tile.get("near_blocks"):
			block = "crystal-blocks"
			ore = "air"
		ore_results.append({"floor": floor, "block": block, "ore": ore, "cluster_chance_checked": cluster_checked, "orbs_chance_checked": orbs_checked, "blocks_chance_checked": blocks_checked})
	ops.append(["remove_props_pass"])
	ops.append(["trim_dark"])
	var vent_count: int = 0
	for tile in vent_tiles:
		var floor: String = tile.get("floor")
		if (floor == "rhyolite" or floor == "rough-rhyolite") and tile.get("chance") and tile.get("neighbors_ok"):
			vent_count += 1
	ops.append(["vents", min_vents, vent_count])
	var iterations: int = 0
	var retry_results: Array = []
	var round_index: int = 0
	while vent_count < min_vents and round_index < retry_rounds.size():
		var entered: bool = iterations < 5
		iterations += 1
		if not entered:
			break
		for tile in retry_rounds[round_index]:
			var result: Dictionary = {"placed": false, "chance_factor": PackedFloat32Array([0.00018 * float(1 + iterations)])[0]}
			if tile.get("chance") and not tile.get("within_spawn"):
				var tile_floor: String = tile.get("floor")
				if tile_floor != "crystalline-stone" and tile_floor != "crystal-floor" and tile.get("neighbors_ok"):
					var floor: String = "rhyolite"
					var second_floor: String = "rhyolite-crater"
					var vent: String = "rhyolite-vent"
					var x_dir: int = 1
					if tile_floor == "beryllic-stone" or tile_floor == "arkyic-stone":
						floor = "arkyic-stone"
						second_floor = "arkyic-stone"
						vent = "arkyic-vent"
					elif tile_floor == "yellow-stone" or tile_floor == "yellow-stone-plates" or tile_floor == "regolith":
						floor = "yellow-stone"
						second_floor = "yellow-stone-plates"
						vent = "yellow-stone-vent"
					elif tile_floor == "red-stone" or tile_floor == "dense-red-stone":
						floor = "dense-red-stone"
						second_floor = "dense-red-stone"
						vent = "red-stone-vent"
						x_dir = -1
					elif tile_floor == "carbon-stone":
						floor = "carbon-stone"
						second_floor = "carbon-stone"
						vent = "carbon-vent"
					vent_count += 1
					var crad: int = tile.get("crad")
					var crad2: int = crad * crad
					var rcy: float = PackedFloat32Array([float(tile.get("cy")) + float(tile.get("cx")) * 0.9])[0]
					var included: bool = float(tile.get("cx") * tile.get("cx")) + rcy * rcy <= float(crad2) - tile.get("circle_noise")
					var dest_floor: String = tile.get("dest_floor")
					var dest_block: String = tile.get("dest_block")
					if included and tile.get("dest_steam") == 0.0 and dest_floor != "rough-rhyolite" and dest_floor != "arkycite-floor" and dest_floor != "slag":
						dest_floor = second_floor if tile.get("chance_second") else floor
						if tile.get("dest_static"):
							dest_block = tile.get("dest_wall")
					result = {"placed": true, "chance_factor": result.get("chance_factor"), "floor": floor, "second_floor": second_floor, "vent": vent, "x_dir": x_dir, "crad": crad, "crad2": crad2, "circle_included": included, "dest_floor": dest_floor, "dest_block": dest_block}
			retry_results.append(result)
		round_index += 1
	ops.append(["retry_vents", iterations, vent_count])
	ops.append(["overlay_cleanup"])
	ops.append(["decoration", 0.017])
	ops.append(["place_launch_loadout", spawn.duplicate()])
	return {"hot_pass": hot_pass, "hot_results": hot_results, "regolith_results": regolith_results, "length": length, "trns": trns, "spawn": spawn, "end": end, "maxd": maxd, "ark_results": ark_results, "detail_results": detail_results, "ore_results": ore_results, "vent_count": vent_count, "iterations": iterations, "retry_results": retry_results, "env": default_env, "place_range_check": true, "waves": false, "hide_spawns": false, "ops": ops}

# SerpuloPlanetGenerator.rawHeight (N2805,
# SerpuloPlanetGenerator.java:67-69): noise
# descriptor, pow curve 2.3, water offset
# normalized; negative noise gives NaN.
static func source_serpulo_planet_generator_raw_height_state(seed: int, scl: float, height_y_offset: float, height_scl: float, water_offset: float, position: Vector3, noise_result: float) -> Dictionary:
	var height: float = (pow(noise_result * height_scl, 2.3) + water_offset) / (1.0 + water_offset)
	return {"height": height, "ops": [["simplex_noise3d", seed, 7, 0.5, 1.0 / 3.0, position.x * scl, position.y * scl + height_y_offset, position.z * scl]]}

# SerpuloPlanetGenerator.onSectorCaptured
# (N2794, SerpuloPlanetGenerator.java:
# 72-74): sector identity plus one mesh
# reload descriptor op, same shape as
# onSectorLost (N2787). Before
# onSectorLost (77) in Java order.
static func source_serpulo_on_sector_captured_state(sector: Variant) -> Dictionary:
	return {"ops": [{"op": "reload_mesh_async"}], "sector": sector}


# SerpuloPlanetGenerator.onSectorLost (N2787,
# SerpuloPlanetGenerator.java:77-79): sector
# identity plus one mesh reload descriptor
# op. Before beforeSaveWrite (Java 82).
static func source_serpulo_planet_generator_on_sector_lost_state(sector: Variant) -> Dictionary:
	return {"ops": [{"op": "reload_mesh_async"}], "sector": sector}

# SerpuloPlanetGenerator.beforeSaveWrite(Sector) (N2757, SerpuloPlanetGenerator.java:82-84):
# Frame: sector identity passthrough plus one
# reload_mesh_async descriptor op (the planet mesh
# reload body is not ported). Before isEmissive
# (Java 87) in Java order.
static func source_serpulo_planet_generator_before_save_write_state(sector: Variant) -> Dictionary:
	return {"ops": [{"op": "reload_mesh_async"}], "sector": sector}

# SerpuloPlanetGenerator.isEmissive() (N2594, SerpuloPlanetGenerator.java:87-89):
#     public boolean isEmissive(){
#         return true;
#     }
# A trivial-default constant: Serpulo is always
# emissive. The function takes no params (the
# N2486 zero-param precedent). This is the sixth
# function in this file -- the third N2594
# constant, after ErekirPlanetGenerator in
# alphabetical class order. The decl is also
# shared with the HexMesher interface default
# (false, graphics cluster -> C11, NOT in the
# C08 inventory, HexMesher.java:21) -- the
# decl+return pair is empty, so this is not a
# twin (draft C8-23 §4 trap (1)).
static func source_serpulo_planet_generator_is_emissive_state() -> Dictionary:
	return {"is_emissive": true}

# SerpuloPlanetGenerator.allowNumberedLaunch(Sector) (N2645, SerpuloPlanetGenerator.java:91-92):
#     public boolean allowNumberedLaunch(Sector s){
#         return s.hasBase() && !s.isAttacked() && (s.info.bestCoreType.size >= 4 || s.isBeingPlayed() && state.rules.defaultTeam.cores().contains(b -> b.block.size >= 4));
#     }
# Frame: five precomputed inputs keep the Java && / || structure and
# precedence (&& before ||); the live cores() lookup becomes the
# any_default_team_core_size_ge_4 bool. Callee of A11.5 (allowLanding).
# Third of the six N2645 bundled methods, after isEmissive (Java 87) and
# before allowLanding (Java 96).
static func source_serpulo_planet_generator_allow_numbered_launch_state(has_base: bool, is_attacked: bool, best_core_type_size: int, is_being_played: bool, any_default_team_core_size_ge_4: bool) -> Dictionary:
	return {"allow_numbered_launch": has_base and not is_attacked and (best_core_type_size >= 4 or (is_being_played and any_default_team_core_size_ge_4))}

# SerpuloPlanetGenerator.allowLanding(Sector) (N2629, SerpuloPlanetGenerator.java:96-97):
#     public boolean allowLanding(Sector sector){
#         return sector.planet.allowLaunchToNumbered && (sector.hasBase() || sector.near().contains(this::allowNumberedLaunch));
#     }
# Like PlanetGenerator.allowLanding, but the near
# branch asks whether any neighbour allows a
# numbered launch (this::allowNumberedLaunch,
# SerpuloPlanetGenerator.java:91) instead of
# whether it has a base. The frame carries the
# three precomputed bools -- never the live
# Sector or Planet, and Sector.hasBase is NOT
# ported here (live, draft C8-28 §4). Fifth of
# the seven N2629 bundled methods, after
# isEmissive (Java 87) and before the Tantros
# block.
# TRAP (near branch): a neighbour counts when it
# allows a numbered launch, not when it has a
# base.
static func source_serpulo_planet_generator_allow_landing_state(allow_launch_to_numbered: bool, has_base: bool, any_near_allow_numbered_launch: bool) -> Dictionary:
	return {"allow_landing": allow_launch_to_numbered and (has_base or any_near_allow_numbered_launch)}

# SerpuloPlanetGenerator.findLaunchCandidate(Sector, Sector) (N2710, SerpuloPlanetGenerator.java:101-110):
# Same frame as the PlanetGenerator sibling above.
# Numbered destinations (no preset, or preset without
# requireUnlock) launch only from a sector that
# allowNumberedLaunch (N2645 sibling model): the selected
# sector when it is near the destination (near_ids
# membership models Sector.isNear adjacency), else the
# FIRST near sector passing the check (Seq.find order).
# A requireUnlock preset delegates to the super model in
# this same slice, loadout frame included. After
# allowLanding (Java 96), before getLockedText
# (Java 114) in Java order.
static func source_serpulo_planet_generator_find_launch_candidate_state(destination: Dictionary, selected: Dictionary, sectors: Array, loadout: Array) -> Dictionary:
	if not bool(destination.get("preset_present", false)) or not bool(destination.get("require_unlock", false)):
		var near_ids: Array = destination.get("near_ids", [])
		if bool(selected.get("present", false)) and near_ids.has(int(selected.get("id", -1))) and _find_launch_allow_numbered(selected):
			return {"has_launch_sector": true, "launch_sector_id": int(selected.get("id", -1))}
		for near_id in near_ids:
			var near_sector: Dictionary = _find_launch_sector_by_id(sectors, int(near_id))
			if not near_sector.is_empty() and _find_launch_allow_numbered(near_sector):
				return {"has_launch_sector": true, "launch_sector_id": int(near_id)}
		return {"has_launch_sector": false, "launch_sector_id": -1}
	return source_planet_generator_find_launch_candidate_state(destination, selected, sectors, loadout)

# SerpuloPlanetGenerator.getLockedText(Sector, StringBuilder) (N2657, SerpuloPlanetGenerator.java:114-122):
#     public void getLockedText(Sector hovered, StringBuilder out){
#         if((hovered.preset == null || !hovered.preset.requireUnlock) && hovered.near().contains(Sector::hasBase)){
#             if(hovered.isShielded()){
#                 out.append("[red]").append(Iconc.defense).append("[]").append(Core.bundle.get("sector.shielded"));
#             }else{
#                 out.append("[red]").append(Iconc.cancel).append("[]").append(Blocks.coreFoundation.emoji()).append(Core.bundle.get("sector.foundationrequired"));
#             }
#         }else{
#             super.getLockedText(hovered, out);
#         }
#     }
# VOID in Java -- GD returns the built string.
# The frame carries the preset gate (preset ==
# null || !requireUnlock), the near-has-base
# check and isShielded as precomputed bools;
# the defense/cancel icons, the
# core-foundation emoji and both bundle
# strings precomputed; the super result (base
# PlanetGenerator.getLockedText, same slice)
# precomputed as base_locked_text for the else
# branch. GD only picks the branch and
# concatenates. After allowLanding (Java 96)
# and before Tantros getHeight in Java order.
static func source_serpulo_planet_generator_get_locked_text_state(preset_unlocked_or_null: bool, near_has_base: bool, is_shielded: bool, defense_icon: String, cancel_icon: String, core_foundation_emoji: String, shielded_text: String, foundation_required_text: String, base_locked_text: String) -> Dictionary:
	if preset_unlocked_or_null and near_has_base:
		if is_shielded:
			return {"locked_text": "[red]" + defense_icon + "[]" + shielded_text}
		return {"locked_text": "[red]" + cancel_icon + "[]" + core_foundation_emoji + foundation_required_text}
	return {"locked_text": base_locked_text}

# SerpuloPlanetGenerator.getHeight (N2805,
# SerpuloPlanetGenerator.java:127-130): raw
# height floored at the water level; NaN on
# either side propagates like Math.max.
static func source_serpulo_planet_generator_get_height_state(raw_height: float, water: float) -> Dictionary:
	var height: float = NAN if is_nan(raw_height) or is_nan(water) else maxf(raw_height, water)
	return {"height": height}

# SerpuloPlanetGenerator.getColor (N2872,
# SerpuloPlanetGenerator.java:133-138):
# twin-register owner N2787 (decl + out.set
# line not re-claimed). Salt swaps to sand
# before map color/albedo read; alpha is
# 1 - albedo. Between getHeight (Java 127)
# and getEmissiveColor (Java 141).
static func source_serpulo_planet_generator_get_color_state(position: Vector3, block: String, map_color: Color, albedo: float, sand_map_color: Color, sand_albedo: float) -> Dictionary:
	var swapped: bool = block == "salt"
	var effective_block: String = "sand" if swapped else block
	var effective_color: Color = sand_map_color if swapped else map_color
	var effective_albedo: float = sand_albedo if swapped else albedo
	return {"block": effective_block, "color": Color(effective_color.r, effective_color.g, effective_color.b, 1.0 - effective_albedo), "swapped": swapped, "ops": [["get_block", position, true]]}

# SerpuloPlanetGenerator.getEmissiveColor (N2833,
# SerpuloPlanetGenerator.java:141-179): sector scan
# enemy-uncaptured vs else-if base, light scale cap
# then pow5-out only below 1, near/far metal legs,
# capture leg only when the first leg fails; noise
# values precomputed, out color unchanged on none.
static func _serpulo_emissive_mix(base: Color, mul_factor: float, target: Color, lerp_t: float) -> Color:
	var r: float = clampf(base.r * mul_factor, 0.0, 1.0)
	var g: float = clampf(base.g * mul_factor, 0.0, 1.0)
	var b: float = clampf(base.b * mul_factor, 0.0, 1.0)
	return Color(r + (target.r - r) * lerp_t, g + (target.g - g) * lerp_t, b + (target.b - b) * lerp_t, base.a + (target.a - base.a) * lerp_t)

static func source_serpulo_get_emissive_color_state(position: Vector3, seed: int, sectors: Array, crux_color: Color, sharded_color: Color, out_color: Color, near_noise: float, far_noise: float, capture_noise: float, mul_noise: float, lerp_noise: float) -> Dictionary:
	var base_pos := Vector3(0.9341721, 0.0, 0.3568221)
	var dst: float = 999.0
	var capture_dst: float = 999.0
	var light_scl: float = 0.0
	for sector in sectors:
		if sector.get("has_enemy_base", false) and not sector.get("is_captured", false):
			var offset: float = float(sector.get("difficulty", 0.0)) / 10.0 * 0.03 - 0.03 if sector.get("preset_present", false) else 0.0
			dst = minf(dst, position.distance_to(sector.get("tile_v")) - offset)
		elif sector.get("has_base", false):
			var cdst: float = position.distance_to(sector.get("tile_v"))
			if cdst < capture_dst:
				capture_dst = cdst
				light_scl = float(sector.get("light_coverage", 0.0))
	light_scl = minf(light_scl / 50000.0, 1.3)
	if light_scl < 1.0:
		light_scl = 1.0 - pow(1.0 - light_scl, 5.0)
	var base_dst: float = position.distance_to(base_pos)
	var near_base: bool = base_dst < 0.3
	var ops: Array = []
	var branch: String = "none"
	var result: Color = out_color
	var capture_checked: bool = false
	var first_leg: bool
	if near_base:
		ops.append(["simplex_noise3d", seed + 1, 3, 0.4, 5.5, position.x, position.y + 200.0, position.z])
		var freq_leg: float = 1.0 if fmod(base_dst, 0.05) < 0.025 else 0.0
		first_leg = dst * 0.25 + near_noise * 0.08 + freq_leg * 0.07 < 0.08
	else:
		ops.append(["simplex_noise3d", seed, 3, 0.4, 9.0, position.x, position.y + 370.0, position.z])
		first_leg = dst * 0.25 + far_noise * 0.06 < 0.045
	if first_leg:
		branch = "crux"
		ops.append(["simplex_noise3d", seed, 1, 1, 9.0, position.x, position.y + 99.0, position.z])
		ops.append(["simplex_noise3d", seed, 1, 1, 9.0, position.x, position.y + 999.0, position.z])
		result = _serpulo_emissive_mix(crux_color, 0.8 + mul_noise * 0.4, sharded_color, 0.2 * lerp_noise)
	else:
		capture_checked = true
		ops.append(["simplex_noise3d", seed, 3, 0.4, 9.0, position.x, position.y + 600.0, position.z])
		if capture_dst * 0.25 + capture_noise * 0.07 < 0.05 * light_scl:
			branch = "sharded"
			ops.append(["simplex_noise3d", seed, 1, 1, 9.0, position.x, position.y + 99.0, position.z])
			ops.append(["simplex_noise3d", seed, 1, 1, 9.0, position.x, position.y + 999.0, position.z])
			result = _serpulo_emissive_mix(sharded_color, 0.7 + mul_noise * 0.4, crux_color, 0.3 * lerp_noise)
	return {"out_color": result, "branch": branch, "dst": dst, "capture_dst": capture_dst, "light_scl": light_scl, "near_base": near_base, "capture_checked": capture_checked, "ops": ops}

# SerpuloPlanetGenerator.genTile (N2805,
# SerpuloPlanetGenerator.java:182-190): floor
# from getBlock visualOnly false, dark panel
# swap before the wall read, ridged air
# strict over 0.31.
static func source_serpulo_planet_generator_gen_tile_state(seed: int, position: Vector3, block: String, floor_wall: String, dark_panel_3_wall: String, ridged: float) -> Dictionary:
	var swapped: bool = block == "dark-panel-6"
	var floor: String = "dark-panel-3" if swapped else block
	var tile_block: String = dark_panel_3_wall if swapped else floor_wall
	if ridged > 0.31:
		tile_block = "air"
	return {"floor": floor, "block": tile_block, "swapped": swapped, "ops": [["get_block", position, false], ["ridged_noise3d", seed + 1, position.x, position.y, position.z, 2, 22]]}

# SerpuloPlanetGenerator.getBlock (N2805,
# SerpuloPlanetGenerator.java:194-234): temp
# lerp, height scale clamp, arr index (row
# clamp bound is the column count, bug kept),
# tar branch, visual-only metal floor near
# the base with freq legs; metal noise only
# evaluated inside the visual leg.
static func source_serpulo_planet_generator_get_block_state(seed: int, scl: float, position: Vector3, raw_height: float, tnoise: float, tar_noise: float, arr: Array, tars: Dictionary, visual_only: bool, base_pos: Vector3, sectors: Array, metal_noise: float) -> Dictionary:
	var px: float = position.x * scl
	var py: float = position.y * scl
	var pz: float = position.z * scl
	var temp: float = NAN if is_nan(absf(py * 2.0) / scl) else clampf(absf(py * 2.0) / scl, 0.0, 1.0)
	temp = temp + (tnoise - temp) * 0.5
	var height: float = NAN if is_nan(raw_height * 1.2) else clampf(raw_height * 1.2, 0.0, 1.0)
	var tar: float = tar_noise * 0.3 + position.distance_to(Vector3(0, 0, 1)) * 0.2
	var ops: Array = [["raw_height", position], ["simplex_noise3d", seed, 7, 0.56, 1.0 / 3.0, px, py + 999.0 - 0.1, pz], ["simplex_noise3d", seed, 4, 0.55, 0.5, px, py + 999.0, pz]]
	var cols: int = arr[0].size()
	var row: int = clampi(0 if is_nan(temp * arr.size()) else int(temp * arr.size()), 0, cols - 1)
	var col: int = clampi(0 if is_nan(height * cols) else int(height * cols), 0, cols - 1)
	var dst: float = 999.0
	var metal_checked: bool = false
	if row >= arr.size():
		return {"block": "", "temp": temp, "height": height, "tar": tar, "row": row, "col": col, "res": "", "dst": dst, "metal_checked": metal_checked, "throws": "ArrayIndexOutOfBoundsException", "ops": ops}
	var res: String = arr[row][col]
	var block: String = res
	if tar > 0.5:
		block = tars.get(res, res)
	else:
		var base_dst: float = position.distance_to(base_pos)
		if visual_only and base_dst * base_dst < 0.65 * 0.65:
			for sector in sectors:
				if sector.get("has_enemy_base", false):
					dst = minf(dst, position.distance_to(sector.get("tile_v")))
			metal_checked = true
			ops.append(["simplex_noise3d", seed, 3, 0.4, 5.5, position.x, position.y + 200.0, position.z])
			var freq_leg: float = 0.07 if fmod(base_dst, 0.05) < 0.025 else 0.0
			if dst * 0.85 + metal_noise * 0.015 + freq_leg < 0.15:
				block = "metal-floor" if fmod(base_dst + 0.01, 0.07) < 0.07 * 0.65 else "dark-panel-6"
	return {"block": block, "temp": temp, "height": height, "tar": tar, "row": row, "col": col, "res": res, "dst": dst, "metal_checked": metal_checked, "throws": "", "ops": ops}

# SerpuloPlanetGenerator.noise (N2805,
# SerpuloPlanetGenerator.java:237-240):
# projected point scaled by 5, inverse scl,
# precomputed noise times float mag.
static func source_serpulo_planet_generator_noise_state(seed: int, x: float, y: float, octaves: float, falloff: float, scl: float, mag: float, projected: Vector3, noise_result: float) -> Dictionary:
	var value: float = PackedFloat32Array([noise_result * PackedFloat32Array([mag])[0]])[0]
	return {"value": value, "ops": [["project", x, y], ["simplex_noise3d", seed, octaves, falloff, 1.0 / scl, projected.x * 5.0, projected.y * 5.0, projected.z * 5.0]]}


# SerpuloPlanetGenerator.generate (N2834, SLOT-C7
# part 1, SerpuloPlanetGenerator.java:243-742):
# noise/chance-value descriptor; random/noise
# values and Room connect results precomputed
# (Room methods ported N2833, not re-claimed).
static func source_serpulo_generate_state(width: int, height: int, rooms: int, room_positions: Array, sector_threat: float, enemy_spawns: int, spawn_candidates: Array, connections: int, connection_pairs: Array, total: int, waters: int, seed: int, sector_id: int, poles: float, coal_noise: float, titanium_noise: float, thorium_noise: float, scrap_chance: bool, freq_randoms: Array, ruin_count: int, ruin_placed: int, has_enemy_base: bool, ground_spawns: int, default_env: int, waves_result: Variant) -> Dictionary:
	var ops: Array = [["cells", 4], ["distort", 10.0, 12.0]]
	var radius: float = PackedFloat32Array([float(width) / 2.0 / sqrt(3.0)])[0]
	var roomseq: Array = []
	for pos in room_positions:
		roomseq.append([int(pos[0]), int(pos[1]), int(pos[2])])
	var enemy_spawns_max: int = maxi(int(PackedFloat32Array([sector_threat * 4.0])[0]), 1)
	var spawn: Array = []
	var enemies: Array = []
	var spawn_attempts: int = 0
	for i in spawn_candidates.size():
		spawn_attempts += 1
		var cand: Dictionary = spawn_candidates[i]
		if int(cand.get("water_tiles")) <= 4 or i * 5 + 5 >= 360:
			spawn = [int(cand.get("cx")), int(cand.get("cy")), int(cand.get("spawn_radius"))]
			roomseq.append(spawn)
			for e in cand.get("enemies", []):
				var eroom: Array = [int(e[0]), int(e[1]), int(e[2])]
				roomseq.append(eroom)
				enemies.append(eroom)
			break
	for room in roomseq:
		ops.append(["erase", room[0], room[1], room[2]])
	for pair in connection_pairs:
		ops.append(["connect", pair[0], pair[1]])
	for idx in roomseq.size():
		ops.append(["spawn_connect", idx])
	ops.append(["cells", 1])
	var naval: bool = float(waters) / float(total) >= 0.19
	if naval:
		for idx in enemies.size():
			ops.append(["connect_liquid", idx])
	ops.append(["distort", 10.0, 6.0])
	ops.append(["rivers"])
	ops.append(["shoreline"])
	if naval:
		ops.append(["deepen"])
	var ores: Array = ["ore-copper", "ore-lead"]
	if PackedFloat32Array([coal_noise * 0.5 + poles])[0] > PackedFloat32Array([0.25 * 1.3])[0]:
		ores.append("ore-coal")
	if PackedFloat32Array([titanium_noise * 0.5 + poles])[0] > PackedFloat32Array([0.5 * 1.3])[0]:
		ores.append("ore-titanium")
	var thorium_id_checked: bool = PackedFloat32Array([thorium_noise * 0.5 + poles])[0] > PackedFloat32Array([0.7 * 1.3])[0]
	if thorium_id_checked and sector_id != 218:
		ores.append("ore-thorium")
	if scrap_chance:
		ores.append("ore-scrap")
	var frequencies: Array = []
	for i in ores.size():
		frequencies.append(PackedFloat32Array([float(freq_randoms[i]) - float(i) * 0.01 + poles * 0.04])[0])
	ops.append(["ore_pass", ores.duplicate()])
	ops.append(["trim_dark"])
	ops.append(["median", 2])
	ops.append(["inverse_flood_fill", spawn.duplicate()])
	ops.append(["tech"])
	ops.append(["detail_pass"])
	var ruin_placed_effective: int = 0
	if ruin_count > 0:
		ruin_placed_effective = ruin_placed
		ops.append(["ruins", ruin_count, ruin_placed])
	ops.append(["remove_invalid_ores"])
	ops.append(["place_launch_loadout", spawn.duplicate()])
	for eroom in enemies:
		ops.append(["enemy_spawn_overlay", eroom[0], eroom[1]])
	var difficulty: float = sector_threat
	var attack_mode: bool = has_enemy_base
	var win_wave: int = 0
	if has_enemy_base:
		ops.append(["basegen_generate", enemies.size()])
	else:
		win_wave = 10 + 5 * int(maxf(PackedFloat32Array([difficulty * 10.0])[0], 1.0))
	var wave_spacing: float = PackedFloat32Array([7800.0 + (3600.0 - 7800.0) * maxf(difficulty - 0.4, 0.0)])[0]
	var ground_spawns_evaluated: bool = attack_mode
	var waves_args: Array = [difficulty, sector_id, attack_mode, attack_mode and ground_spawns == 0, naval]
	ops.append(["waves_generate", waves_args.duplicate()])
	return {"radius": radius, "roomseq": roomseq, "spawn": spawn, "enemies": enemies, "spawn_attempts": spawn_attempts, "enemy_spawns_max": enemy_spawns_max, "connections_min": maxi(rooms - 1, 1), "connections_max": rooms + 3, "naval": naval, "ores": ores, "frequencies": frequencies, "thorium_id_checked": thorium_id_checked, "ruin_placed_effective": ruin_placed_effective, "attack_mode": attack_mode, "win_wave": win_wave, "wave_spacing": wave_spacing, "waves": true, "env": default_env, "enemy_core_build_radius": 600.0, "waves_args": waves_args, "ground_spawns_evaluated": ground_spawns_evaluated, "spawns": waves_result, "ops": ops}

# SerpuloPlanetGenerator.Room methods (N2833,
# SerpuloPlanetGenerator.java:256-325, local class
# inside generate): pathfind/brush and join legs as
# descriptor ops, random/noise values precomputed.
static func source_serpulo_room_join_state(x1: int, y1: int, x2: int, y2: int, nscl_rand: float, stroke: int, path: Array) -> Dictionary:
	var nscl: float = PackedFloat32Array([nscl_rand * 6.0])[0]
	var heuristic: Dictionary = {"solid_cost": 50.0, "open_cost": 0.0, "octaves": 2, "falloff": 0.4, "noise_scl": 1.0 / nscl, "noise_mag": 500.0}
	return {"nscl": nscl, "stroke": stroke, "heuristic": heuristic, "ops": [["random", 100.0, 140.0], ["random", 3, 9], ["pathfind", x1, y1, x2, y2, nscl, "manhattan"], ["brush", path, stroke]]}

static func _serpulo_room_midpoint(room: Dictionary, to: Dictionary, width: int, height: int, offset: Vector2) -> Vector2:
	var midpoint := Vector2((float(to.get("x")) + float(room.get("x"))) * 0.5, (float(to.get("y")) + float(room.get("y"))) * 0.5)
	midpoint += offset
	midpoint -= Vector2(width / 2.0, height / 2.0)
	var limit_len: float = width / 2.0 / sqrt(3.0)
	if midpoint.length() > limit_len:
		midpoint = midpoint.normalized() * limit_len
	midpoint += Vector2(width / 2.0, height / 2.0)
	return midpoint

static func source_serpulo_room_connect_state(room: Dictionary, to: Dictionary, connected_ids: Array, indirect_paths: bool, width: int, height: int, chance_result: bool, random_direction: Vector2) -> Dictionary:
	var connected: Array = connected_ids.duplicate()
	var added: bool = not connected.has(to.get("id"))
	if added:
		connected.append(to.get("id"))
	if not added or to.get("id") == room.get("id"):
		return {"connected_ids": connected, "midpoint": Vector2.ZERO, "mx": 0, "my": 0, "ops": [], "returned_early": true}
	var raw_mid := Vector2((float(to.get("x")) + float(room.get("x"))) * 0.5, (float(to.get("y")) + float(room.get("y"))) * 0.5)
	var self_pos := Vector2(float(room.get("x")), float(room.get("y")))
	var offset: Vector2
	if indirect_paths:
		var ang: float = rad_to_deg(atan2(float(room.get("y")) - float(to.get("y")), float(room.get("x")) - float(to.get("x"))))
		if ang < 0.0:
			ang += 360.0
		ang += 90.0 * (1.0 if chance_result else -1.0)
		offset = Vector2(1, 0).rotated(deg_to_rad(ang)) * (raw_mid.distance_to(self_pos) * 2.0)
	else:
		offset = random_direction * raw_mid.distance_to(self_pos)
	var midpoint: Vector2 = _serpulo_room_midpoint(room, to, width, height, offset)
	var mx: int = int(midpoint.x)
	var my: int = int(midpoint.y)
	return {"connected_ids": connected, "midpoint": midpoint, "mx": mx, "my": my, "ops": [["next_float"], ["join", room.get("x"), room.get("y"), mx, my], ["join", mx, my, to.get("x"), to.get("y")]], "returned_early": false}

static func source_serpulo_room_join_liquid_state(x1: int, y1: int, x2: int, y2: int, nscl_rand: float, rad: int, path: Array, width: int, height: int, cells: Dictionary) -> Dictionary:
	var nscl: float = PackedFloat32Array([nscl_rand * 6.0])[0]
	var avoid: int = 2 + rad
	var heuristic: Dictionary = {"solid_or_dry_cost": 70.0, "open_cost": 0.0, "octaves": 2, "falloff": 0.4, "noise_scl": 1.0 / nscl, "noise_mag": 500.0}
	var ops: Array = [["random", 100.0, 140.0], ["random", 7, 11], ["pathfind", x1, y1, x2, y2, nscl, "manhattan"]]
	var skipped: int = 0
	for t in path:
		var tx: int = int(t.get("x"))
		var ty: int = int(t.get("y"))
		if (tx - x2) * (tx - x2) + (ty - y2) * (ty - y2) <= avoid * avoid:
			skipped += 1
			continue
		for dx in range(-rad, rad + 1):
			for dy in range(-rad, rad + 1):
				var wx: int = tx + dx
				var wy: int = ty + dy
				if wx >= 0 and wy >= 0 and wx < width and wy < height and dx * dx + dy * dy < rad * rad:
					ops.append(["set_block", wx, wy, "air"])
					var cell: Dictionary = cells.get("%d,%d" % [wx, wy], {})
					if dx * dx + dy * dy < (rad - 1) * (rad - 1) and not cell.get("is_liquid", false):
						var floor_name: String = cell.get("floor", "")
						ops.append(["set_floor", wx, wy, "sand-water" if floor_name == "sand" or floor_name == "salt" else "darksand-tainted-water"])
	return {"nscl": nscl, "rad": rad, "avoid": avoid, "heuristic": heuristic, "ops": ops, "skipped": skipped}

static func source_serpulo_room_connect_liquid_state(room: Dictionary, to: Dictionary, width: int, height: int, random_direction: Vector2) -> Dictionary:
	if to.get("id") == room.get("id"):
		return {"midpoint": Vector2.ZERO, "mx": 0, "my": 0, "ops": [], "returned_early": true}
	var raw_mid := Vector2((float(to.get("x")) + float(room.get("x"))) * 0.5, (float(to.get("y")) + float(room.get("y"))) * 0.5)
	var offset: Vector2 = random_direction * raw_mid.distance_to(Vector2(float(room.get("x")), float(room.get("y"))))
	var midpoint: Vector2 = _serpulo_room_midpoint(room, to, width, height, offset)
	var mx: int = int(midpoint.x)
	var my: int = int(midpoint.y)
	return {"midpoint": midpoint, "mx": mx, "my": my, "ops": [["next_float"], ["join_liquid", room.get("x"), room.get("y"), mx, my], ["join_liquid", mx, my, to.get("x"), to.get("y")]], "returned_early": false}

# TantrosPlanetGenerator.getHeight(Vec3) (N2594, TantrosPlanetGenerator.java:28-30):
#     public float getHeight(Vec3 position){
#         return 0;
#     }
# A trivial-default constant: the Java int
# literal 0 becomes the GD float 0.0. The
# function takes no params (the N2486 zero-param
# precedent) -- the Vec3 position is not
# modeled, the constant needs no frame value.
# This is the seventh function in this file --
# the fourth N2594 constant, after
# SerpuloPlanetGenerator in alphabetical class
# order, and within Tantros in Java order
# (getHeight 28 before getSizeScl 39). Do NOT
# confuse it with ErekirPlanetGenerator.
# getHeight() (ErekirPlanetGenerator.java:37-39)
# or SerpuloPlanetGenerator.getHeight()
# (SerpuloPlanetGenerator.java:127-130) -- both
# are Simplex noise via rawHeight, not pure
# (draft C8-23 §4 trap (2)).
static func source_tantros_planet_generator_get_height_state() -> Dictionary:
	return {"height": 0.0}

# TantrosPlanetGenerator.getColor (N2806,
# TantrosPlanetGenerator.java:33-36): depth is
# precomputed noise halved, step round truncates
# toward zero, lerp factor clamped, alpha 0.8,
# float bits packed and discarded in Java.
# Before getSizeScl (Java 39) in Java order.
static func source_tantros_planet_generator_get_color_state(seed: int, position: Vector3, noise_result: float, c1: Color, c2: Color) -> Dictionary:
	var depth: float = noise_result / 2.0
	var rounded: float = 0.0 if is_nan(depth) else int(depth / 0.15) * 0.15
	var t: float = NAN if is_nan(rounded) else clampf(rounded, 0.0, 1.0)
	var out := Color(
		clampf(c1.r + t * (c2.r - c1.r), 0.0, 1.0),
		clampf(c1.g + t * (c2.g - c1.g), 0.0, 1.0),
		clampf(c1.b + t * (c2.b - c1.b), 0.0, 1.0),
		0.8)
	var packed: int = (int(255.0 * out.a) << 24) | (int(255.0 * out.b) << 16) | (int(255.0 * out.g) << 8) | int(255.0 * out.r)
	var bytes := PackedByteArray()
	bytes.resize(4)
	bytes.encode_s32(0, packed if packed < 2147483648 else packed - 4294967296)
	return {"color": out, "depth": depth, "rounded": rounded, "t": t, "packed": packed, "float_bits": bytes.decode_float(0), "ops": [["simplex_noise3d", seed, 2, 0.56, 1.7, position.x, position.y, position.z]]}

# TantrosPlanetGenerator.getSizeScl() (N2594, TantrosPlanetGenerator.java:39-41):
#     public float getSizeScl(){
#         return 2000;
#     }
# A trivial-default constant: the Java int
# literal 2000 becomes the GD float 2000.0. The
# function takes no params (the N2486 zero-param
# precedent). This is the eighth function in
# this file -- the fifth N2594 constant, after
# Tantros getHeight in Java order.
static func source_tantros_planet_generator_get_size_scl_state() -> Dictionary:
	return {"size_scl": 2000.0}

# TantrosPlanetGenerator.addWeather(Sector, Rules) (N2757, TantrosPlanetGenerator.java:44-46):
# Empty override hook. Frame: sector and rules
# identity passthrough (nulls included), ops
# always a fresh empty Array. After getSizeScl
# (Java 39) in Java order.
static func source_tantros_planet_generator_add_weather_state(sector: Variant, rules: Variant) -> Dictionary:
	return {"ops": [], "sector": sector, "rules": rules}

# TantrosPlanetGenerator.genTile (N2806,
# TantrosPlanetGenerator.java:49-63): floor
# from getBlock descriptor, chance legs
# short-circuit on floor token, yellow coral
# overrides purbush, TileGen reset defaults.
# After addWeather (Java 44) in Java order.
static func source_tantros_planet_generator_gen_tile_state(seed: int, position: Vector3, block: String, chance_redweed: bool, chance_purbush: bool, chance_yellow_coral: bool) -> Dictionary:
	var floor: String = block
	var tile_block: String = "air"
	var ops: Array = [["get_block", position]]
	var redmat_checked: bool = floor == "redmat"
	if redmat_checked:
		ops.append(["chance", 0.1])
		if chance_redweed:
			tile_block = "redweed"
	var bluemat_checked: bool = floor == "bluemat"
	if bluemat_checked:
		ops.append(["chance", 0.03])
		if chance_purbush:
			tile_block = "purbush"
		ops.append(["chance", 0.002])
		if chance_yellow_coral:
			tile_block = "yellow-coral"
	return {"floor": floor, "block": tile_block, "overlay": "air", "redmat_checked": redmat_checked, "bluemat_checked": bluemat_checked, "ops": ops}

# TantrosPlanetGenerator.generate (N2806,
# TantrosPlanetGenerator.java:66-82): pass over
# tiles, d8 neighbour darkness max from zero,
# wall when max positive, noise evaluated every
# tile despite the commented body, launch
# loadout at int-divided center.
static func source_tantros_planet_generator_generate_state(width: int, height: int, floor: Array, block: Array, overlay: Array, floor_wall: Array, darkness: Dictionary, noise: Array) -> Dictionary:
	var out_block: Array = block.duplicate()
	var block_sets: int = 0
	var noise_evaluated: int = 0
	var d8: Array = [[1, 0], [1, 1], [0, 1], [-1, 1], [-1, 0], [-1, -1], [0, -1], [1, -1]]
	for y in range(height):
		for x in range(width):
			var max_dark: float = 0.0
			for p in d8:
				var value: float = darkness.get(str(x + p[0]) + "," + str(y + p[1]), 0.0)
				max_dark = NAN if is_nan(value) or is_nan(max_dark) else maxf(max_dark, value)
			var tile_block: String = block[y * width + x]
			if max_dark > 0.0:
				tile_block = floor_wall[y * width + x]
			var _noise_value: float = noise[y * width + x]
			noise_evaluated += 1
			if tile_block != block[y * width + x]:
				out_block[y * width + x] = tile_block
				block_sets += 1
	return {"floor": floor.duplicate(), "block": out_block, "overlay": overlay.duplicate(), "block_sets": block_sets, "noise_evaluated": noise_evaluated, "ops": [["place_launch_loadout", width / 2, height / 2]]}

# TantrosPlanetGenerator.rawHeight (N2806,
# TantrosPlanetGenerator.java:84-86): noise
# descriptor, literal octaves/persistence/scale,
# position unscaled.
static func source_tantros_planet_generator_raw_height_state(seed: int, position: Vector3, noise_result: float) -> Dictionary:
	return {"height": noise_result, "ops": [["simplex_noise3d", seed, 8, 0.7, 1.0, position.x, position.y, position.z]]}

# TantrosPlanetGenerator.getBlock (N2806,
# TantrosPlanetGenerator.java:88-99): temp noise
# at doubled coords, row clamp bound is the
# column count so temp >= 1 indexes past the
# single arr row and throws; height scaled and
# clamped for the column.
static func source_tantros_planet_generator_get_block_state(seed: int, position: Vector3, raw_height: float, temp_noise: float, arr: Array) -> Dictionary:
	var height: float = NAN if is_nan(raw_height * 1.2) else clampf(raw_height * 1.2, 0.0, 1.0)
	var cols: int = arr[0].size()
	var row: int = clampi(0 if is_nan(temp_noise * arr.size()) else int(temp_noise * arr.size()), 0, cols - 1)
	var col: int = clampi(0 if is_nan(height * cols) else int(height * cols), 0, cols - 1)
	var ops: Array = [["raw_height", position], ["simplex_noise3d", seed, 8, 0.6, 0.5, position.x * 2.0, position.y * 2.0 + 99.0, position.z * 2.0]]
	if row >= arr.size():
		return {"block": "", "row": row, "col": col, "height": height, "temp": temp_noise, "throws": "ArrayIndexOutOfBoundsException", "ops": ops}
	return {"block": arr[row][col], "row": row, "col": col, "height": height, "temp": temp_noise, "throws": "", "ops": ops}

# BasicGenerator.generate(Tiles, WorldParams)
# (N2804, BasicGenerator.java:32-38): assigns
# tiles/width/height, then the protected
# generate() hook; params unread. Before
# generate() empty hook (40) in Java order.
static func source_basic_generator_generate_tiles_state(tiles_width: int, tiles_height: int, _params: Variant) -> Dictionary:
	return {"width": tiles_width, "height": tiles_height, "ops": [["generate"]]}

# BasicGenerator.generate() (N2794,
# BasicGenerator.java:40-42): empty
# protected hook. Zero-param, ops fresh
# empty. Before median (44) in Java
# order.
static func source_basic_generator_generate_empty_state() -> Dictionary:
	return {"ops": []}


# BasicGenerator.median(int) (N2725, BasicGenerator.java:44-46):
# delegate with percentile exactly 0.5.
static func source_basic_generator_median_state(width: int, height: int, floor_id: Array, block_id: Array, radius: int) -> Dictionary:
	return source_basic_generator_median_percentile_state(width, height, floor_id, block_id, radius, 0.5)

# BasicGenerator.median(int, double) (N2725,
# BasicGenerator.java:48-50): delegate with no target floor.
static func source_basic_generator_median_percentile_state(width: int, height: int, floor_id: Array, block_id: Array, radius: int, percentile: float) -> Dictionary:
	return source_basic_generator_median_full_state(width, height, floor_id, block_id, radius, percentile, false, 0)

# BasicGenerator.median(int, double, Block) (N2725,
# BasicGenerator.java:52-78): neighbour ids collected with
# the circle rule (bounds clamped, within STRICT), sorted,
# index clamp truncating toward zero; non-target tiles are
# skipped in both phases; an empty neighbour list throws
# in Java, modelled as throws with the grid unmodified.
static func source_basic_generator_median_full_state(width: int, height: int, floor_id: Array, block_id: Array, radius: int, percentile: float, has_target_floor: bool, target_floor_id: int) -> Dictionary:
	var floors: Array = []
	var blocks: Array = []
	for i in range(width * height):
		floors.append(0)
		blocks.append(0)
	for x in range(width):
		for y in range(height):
			if has_target_floor and floor_id[y * width + x] != target_floor_id:
				continue
			var floor_ids: Array = []
			var block_ids: Array = []
			for cx in range(maxi(x - radius, 0), mini(x + radius, width - 1) + 1):
				for cy in range(maxi(y - radius, 0), mini(y + radius, height - 1) + 1):
					if (cx - x) * (cx - x) + (cy - y) * (cy - y) < radius * radius:
						floor_ids.append(floor_id[cy * width + cx])
						block_ids.append(block_id[cy * width + cx])
			if floor_ids.is_empty():
				return {"floor_id": floor_id.duplicate(), "block_id": block_id.duplicate(), "throws": true}
			floor_ids.sort()
			block_ids.sort()
			var raw_index: int = 0 if is_nan(percentile) else int(floor_ids.size() * percentile)
			var index: int = clampi(raw_index, 0, floor_ids.size() - 1)
			floors[y * width + x] = floor_ids[index]
			blocks[y * width + x] = block_ids[index]
	var out_floor: Array = floor_id.duplicate()
	var out_block: Array = block_id.duplicate()
	for i in range(width * height):
		if has_target_floor and floor_id[i] != target_floor_id:
			continue
		out_floor[i] = floors[i]
		out_block[i] = blocks[i]
	return {"floor_id": out_floor, "block_id": out_block, "throws": false}

# BasicGenerator.ores(Seq) (N2786,
# BasicGenerator.java:80-94): entries scanned
# last-to-first with break; strict thresholds on
# the precomputed noise pair; no-surface skip.
static func source_basic_generator_ores_state(width: int, height: int, ore: Array, has_surface: Array, entries: Array, noise_first: Array, noise_second: Array) -> Dictionary:
	var out_ore: Array = ore.duplicate()
	var visited: Array = []
	var second_evaluated: int = 0
	for x in range(width) if width > 0 else []:
		for y in range(height) if height > 0 else []:
			visited.append([x, y])
			var idx: int = y * width + x
			if not has_surface[idx]:
				continue
			for i in range(entries.size() - 1, -1, -1):
				if absf(0.5 - float(noise_first[idx][i])) > 0.26:
					second_evaluated += 1
					if absf(0.5 - float(noise_second[idx][i])) > 0.37:
						out_ore[idx] = entries[i]
						break
	return {"ore": out_ore, "visited": visited, "noise_second_evaluated": second_evaluated}

# BasicGenerator.ore(Block, Block, float, float)
# (N2786, BasicGenerator.java:96-105): floor
# identity gate, both thresholds scaled by
# thresh, strict, second noise short-circuited.
static func source_basic_generator_ore_state(width: int, height: int, ore: Array, floor: Array, dest: String, src: String, _i: float, thresh: float, noise_first: Array, noise_second: Array) -> Dictionary:
	var out_ore: Array = ore.duplicate()
	var visited: Array = []
	var second_evaluated: int = 0
	for x in range(width) if width > 0 else []:
		for y in range(height) if height > 0 else []:
			visited.append([x, y])
			var idx: int = y * width + x
			if floor[idx] != src:
				continue
			if absf(0.5 - float(noise_first[idx])) > 0.26 * thresh:
				second_evaluated += 1
				if absf(0.5 - float(noise_second[idx])) > 0.37 * thresh:
					out_ore[idx] = dest
	return {"ore": out_ore, "visited": visited, "noise_second_evaluated": second_evaluated}

# BasicGenerator.oreAround(Block, Block, int,
# float, float) (N2804, BasicGenerator.java:
# 107-129): air+surface gate short-circuits the
# precomputed noise; wall search within
# radius + 0.001 strict; setOverlay on found.
# Radius 0 can never find (centre is air).
static func source_basic_generator_ore_around_state(width: int, height: int, block: Array, has_surface: Array, overlay: Array, ore: String, _ore_id: int, wall: String, air_block: String, radius: int, _scl: float, thresh: float, noise: Array) -> Dictionary:
	var out_overlay: Array = overlay.duplicate()
	var visited: Array = []
	var noise_evaluated: int = 0
	var rad: float = float(radius) + 0.001
	for x in range(width) if width > 0 else []:
		for y in range(height) if height > 0 else []:
			visited.append([x, y])
			var idx: int = y * width + x
			if block[idx] != air_block or not has_surface[idx]:
				continue
			noise_evaluated += 1
			if float(noise[idx]) <= thresh:
				continue
			var found: bool = false
			if radius >= 0:
				for dx in range(x - radius, x + radius + 1):
					for dy in range(y - radius, y + radius + 1):
						if float((dx - x) * (dx - x) + (dy - y) * (dy - y)) < rad * rad and dx >= 0 and dy >= 0 and dx < width and dy < height and block[dy * width + dx] == wall:
							found = true
							break
					if found:
						break
			if found:
				out_overlay[idx] = ore
	return {"overlay": out_overlay, "visited": visited, "noise_evaluated": noise_evaluated}

# BasicGenerator.wallOre(Block, Block, float,
# float) (N2804, BasicGenerator.java:131-153):
# d8 empty-neighbour scan reads live tiles
# (earlier writes visible); noise evaluated
# before the src identity check; dest goes to
# overlay or block by dest.isOverlay().
static func source_basic_generator_wall_ore_state(width: int, height: int, block: Array, ore: Array, src: String, dest: String, dest_is_overlay: bool, _scl: float, thresh: float, noise: Array, air_block: String) -> Dictionary:
	var out_block: Array = block.duplicate()
	var out_ore: Array = ore.duplicate()
	var visited: Array = []
	var noise_evaluated: int = 0
	var d8: Array = [[1, 0], [1, 1], [0, 1], [-1, 1], [-1, 0], [-1, -1], [0, -1], [1, -1]]
	for x in range(width) if width > 0 else []:
		for y in range(height) if height > 0 else []:
			visited.append([x, y])
			var idx: int = y * width + x
			if out_block[idx] == air_block:
				continue
			var empty: bool = false
			for d in range(8):
				var nx: int = x + d8[d][0]
				var ny: int = y + d8[d][1]
				if nx >= 0 and ny >= 0 and nx < width and ny < height and out_block[ny * width + nx] == air_block:
					empty = true
					break
			if not empty:
				continue
			noise_evaluated += 1
			if float(noise[idx]) > thresh and out_block[idx] == src:
				if dest_is_overlay:
					out_ore[idx] = dest
				else:
					out_block[idx] = dest
	return {"block": out_block, "ore": out_ore, "visited": visited, "noise_evaluated": noise_evaluated}

# BasicGenerator.cliffs() (N2717, BasicGenerator.java:155-176):
# row-major grid frame; pass 1 turns static tiles with a
# non-static d8 neighbour into cliff and writes the signed
# byte rotation bitmask, skipped tiles keep their data;
# pass 2 turns remaining static non-cliff into air.
static func source_basic_generator_cliffs_state(width: int, height: int, block: Array, is_static: Array, data: Array, cliff_block: String, air_block: String) -> Dictionary:
	var out_block: Array = block.duplicate()
	var out_data: Array = data.duplicate()
	var d8: Array = [[1, 0], [1, 1], [0, 1], [-1, 1], [-1, 0], [-1, -1], [0, -1], [1, -1]]
	for y in range(height):
		for x in range(width):
			var i: int = y * width + x
			if not is_static[i] or out_block[i] == cliff_block:
				continue
			var rotation: int = 0
			for d in range(8):
				var nx: int = x + d8[d][0]
				var ny: int = y + d8[d][1]
				if nx >= 0 and ny >= 0 and nx < width and ny < height and not is_static[ny * width + nx]:
					rotation |= (1 << d)
			if rotation != 0:
				out_block[i] = cliff_block
			out_data[i] = wrapi(rotation, -128, 128)
	for i in range(width * height):
		if out_block[i] != cliff_block and is_static[i]:
			out_block[i] = air_block
	return {"block": out_block, "data": out_data}

# BasicGenerator.terrain(Block, float, float,
# float) (N2786, BasicGenerator.java:181-196):
# rocks from precomputed noise, centre distance
# and the edge transition bonus; strict > 0.9.
static func source_basic_generator_terrain_state(width: int, height: int, block: Array, dst: String, _scl: float, mag: float, cmag: float, noise: Array) -> Dictionary:
	var out_block: Array = block.duplicate()
	var rocks_out: Array = []
	var visited: Array = []
	for i in range(width * height):
		rocks_out.append(0.0)
	for x in range(width) if width > 0 else []:
		for y in range(height) if height > 0 else []:
			visited.append([x, y])
			var idx: int = y * width + x
			var dx: float = float(x) / float(width) - 0.5
			var dy: float = float(y) / float(height) - 0.5
			var rocks: float = float(noise[idx]) * mag + sqrt(dx * dx + dy * dy) * cmag
			var edge_dist: float = minf(float(x), minf(float(y), minf(absf(float(x - (width - 1))), absf(float(y - (height - 1))))))
			if edge_dist < 5.0:
				rocks += (5.0 - edge_dist) / 5.0 / 1.5
			rocks_out[idx] = rocks
			if rocks > 0.9:
				out_block[idx] = dst
	return {"block": out_block, "rocks": rocks_out, "visited": visited}

# BasicGenerator.noise(Block, Block, int,
# float, float, float) (N2804,
# BasicGenerator.java:198-208): strict
# threshold sets floor always, block only
# when the live block is solid.
static func source_basic_generator_noise_block_state(width: int, height: int, floor: Array, block: Array, floor_token: String, block_token: String, _octaves: int, _falloff: float, _scl: float, threshold: float, noise: Array, block_solid: Array) -> Dictionary:
	var out_floor: Array = floor.duplicate()
	var out_block: Array = block.duplicate()
	var visited: Array = []
	for x in range(width) if width > 0 else []:
		for y in range(height) if height > 0 else []:
			visited.append([x, y])
			var idx: int = y * width + x
			if float(noise[idx]) > threshold:
				out_floor[idx] = floor_token
				if block_solid[idx]:
					out_block[idx] = block_token
	return {"floor": out_floor, "block": out_block, "visited": visited}

# BasicGenerator.overlay(Block, Block, float,
# int, float, float, float) (N2786,
# BasicGenerator.java:210-216): noise, then
# chance, then live floor identity, in order.
static func source_basic_generator_overlay_state(width: int, height: int, ore: Array, floor_token: String, block_token: String, _chance: float, _octaves: int, _falloff: float, _scl: float, threshold: float, noise: Array, chance_result: Array, tile_floor: Array) -> Dictionary:
	var out_ore: Array = ore.duplicate()
	var visited: Array = []
	var chance_evaluated: int = 0
	for x in range(width) if width > 0 else []:
		for y in range(height) if height > 0 else []:
			visited.append([x, y])
			var idx: int = y * width + x
			if float(noise[idx]) > threshold:
				chance_evaluated += 1
				if chance_result[idx] and tile_floor[idx] == floor_token:
					out_ore[idx] = block_token
	return {"ore": out_ore, "visited": visited, "chance_evaluated": chance_evaluated}

# BasicGenerator.tech() (N2767,
# BasicGenerator.java:218-220): delegate to the
# 3-block overload with the dark panel floors and
# dark metal wall (content names dark-panel-3,
# dark-panel-4, dark-metal). The overload body
# is not ported here. Between cliffs (155) and
# each (274) in Java order.
static func source_basic_generator_tech_state() -> Dictionary:
	return {"ops": [["tech", "dark-panel-3", "dark-panel-4", "dark-metal"]]}

# BasicGenerator.tech(Block, Block, Block)
# (N2804, BasicGenerator.java:222-242):
# 20-tile section borders gated by strict
# section noise 0.63/0.6; floor chance leg,
# dst > 12 from section centre picks floor2;
# wall chance short-circuited by block.solid.
static func source_basic_generator_tech_blocks_state(width: int, height: int, floor: Array, block: Array, has_surface: Array, floor1: String, floor2: String, wall: String, block_solid: Array, noise_first: Array, noise_second: Array, chance_floor: Array, chance_wall: Array) -> Dictionary:
	var out_floor: Array = floor.duplicate()
	var out_block: Array = block.duplicate()
	var visited: Array = []
	var chance_floor_evaluated: int = 0
	var chance_wall_evaluated: int = 0
	for x in range(width) if width > 0 else []:
		for y in range(height) if height > 0 else []:
			visited.append([x, y])
			var idx: int = y * width + x
			if not has_surface[idx]:
				continue
			var mx: int = x % 20
			var my: int = y % 20
			if float(noise_first[idx]) > 0.63 and float(noise_second[idx]) > 0.6 and (mx == 0 or my == 0 or mx == 19 or my == 19):
				chance_floor_evaluated += 1
				if chance_floor[idx]:
					out_floor[idx] = floor1
					if sqrt(float((mx - 10) * (mx - 10) + (my - 10) * (my - 10))) > 12.0:
						out_floor[idx] = floor2
				if block_solid[idx]:
					chance_wall_evaluated += 1
					if chance_wall[idx]:
						out_block[idx] = wall
	return {"floor": out_floor, "block": out_block, "visited": visited, "chance_floor_evaluated": chance_floor_evaluated, "chance_wall_evaluated": chance_wall_evaluated}

# BasicGenerator.distort(float, float) (N2804,
# BasicGenerator.java:244-261): snapshot ids,
# source coords from precomputed noise minus
# mag/2, (int) cast truncates (NaN to 0),
# clamp to grid, write-back after full scan.
static func source_basic_generator_distort_state(width: int, height: int, block_id: Array, floor_id: Array, _scl: float, mag: float, noise_cx: Array, noise_cy: Array) -> Dictionary:
	var out_block: Array = block_id.duplicate()
	var out_floor: Array = floor_id.duplicate()
	var visited: Array = []
	for x in range(width) if width > 0 else []:
		for y in range(height) if height > 0 else []:
			visited.append([x, y])
			var idx: int = y * width + x
			var cx: float = float(x) + float(noise_cx[idx]) - mag / 2.0
			var cy: float = float(y) + float(noise_cy[idx]) - mag / 2.0
			var sx: int = clampi(0 if is_nan(cx) else int(cx), 0, width - 1)
			var sy: int = clampi(0 if is_nan(cy) else int(cy), 0, height - 1)
			out_block[idx] = block_id[sy * width + sx]
			out_floor[idx] = floor_id[sy * width + sx]
	return {"block_id": out_block, "floor_id": out_floor, "visited": visited}

# BasicGenerator.scatter(Block, Block, float)
# (N2786, BasicGenerator.java:263-272): chance
# gate, floor target wins via else-if.
static func source_basic_generator_scatter_state(width: int, height: int, floor: Array, block: Array, target: String, dst: String, _chance: float, chance_result: Array) -> Dictionary:
	var out_floor: Array = floor.duplicate()
	var out_block: Array = block.duplicate()
	var visited: Array = []
	for x in range(width) if width > 0 else []:
		for y in range(height) if height > 0 else []:
			visited.append([x, y])
			var idx: int = y * width + x
			if not chance_result[idx]:
				continue
			if out_floor[idx] == target:
				out_floor[idx] = dst
			elif out_block[idx] == target:
				out_block[idx] = dst
	return {"floor": out_floor, "block": out_block, "visited": visited}

# BasicGenerator.each(Intc2) (N2725, BasicGenerator.java:274-278):
# callback coordinates in x-major visited order.
static func source_basic_generator_each_state(width: int, height: int) -> Dictionary:
	var visited: Array = []
	for x in range(width) if width > 0 else []:
		for y in range(height) if height > 0 else []:
			visited.append([x, y])
	return {"visited": visited, "count": visited.size()}

# BasicGenerator.cells(int) (N2717, BasicGenerator.java:282-284):
# delegate with birthLimit 16, deathLimit 16, cradius 3.
static func source_basic_generator_cells_state(width: int, height: int, block: Array, is_air: Array, wall: Array, air_block: String, iterations: int) -> Dictionary:
	return source_basic_generator_cells_full_state(width, height, block, is_air, wall, air_block, iterations, 16, 16, 3)

# BasicGenerator.cells(int, int, int, int) (N2717,
# BasicGenerator.java:286-317): GridBits as bool arrays;
# out-of-bounds neighbours count alive, centre never
# counts, within is STRICT dist2 < cradius*cradius, birth
# is strict >, survival is >=, double-buffered per pass.
static func source_basic_generator_cells_full_state(width: int, height: int, block: Array, is_air: Array, wall: Array, air_block: String, iterations: int, birth_limit: int, death_limit: int, cradius: int) -> Dictionary:
	var read: Array = []
	for i in range(width * height):
		read.append(not is_air[i])
	for iteration in range(iterations) if iterations > 0 else []:
		var write: Array = read.duplicate()
		for y in range(height):
			for x in range(width):
				var alive: int = 0
				if cradius >= 0:
					for cx in range(-cradius, cradius + 1):
						for cy in range(-cradius, cradius + 1):
							if (cx == 0 and cy == 0) or cx * cx + cy * cy >= cradius * cradius:
								continue
							var nx: int = x + cx
							var ny: int = y + cy
							if nx < 0 or ny < 0 or nx >= width or ny >= height or read[ny * width + nx]:
								alive += 1
				if read[y * width + x]:
					write[y * width + x] = alive >= death_limit
				else:
					write[y * width + x] = alive > birth_limit
		read = write
	var out_block: Array = []
	for i in range(width * height):
		out_block.append(wall[i] if read[i] else air_block)
	return {"block": out_block}

# BasicGenerator.noise(float, float, double, double) (N2830,
# BasicGenerator.java:321-323): delegate to the abstract
# 6-arg noise with octaves and falloff both widened from the
# int literal 1 to double 1.0; delegate result precomputed,
# x/y stay float32, scl/mag stay double.
static func source_basic_generator_noise_scl_mag_state(x: float, y: float, scl: float, mag: float, delegate_result: float) -> Dictionary:
	return {"value": PackedFloat32Array([delegate_result])[0], "ops": [["noise", PackedFloat32Array([x])[0], PackedFloat32Array([y])[0], 1.0, 1.0, scl, mag]]}

# BasicGenerator.noise(float, float, double, double, double)
# (N2830, BasicGenerator.java:325-329): delegate to the
# abstract 6-arg noise with mag widened from int literal 1
# to double 1.0; fractional octaves pass through as double,
# delegate result precomputed, x/y stay float32.
static func source_basic_generator_noise_octaves_scl_state(x: float, y: float, octaves: float, falloff: float, scl: float, delegate_result: float) -> Dictionary:
	return {"value": PackedFloat32Array([delegate_result])[0], "ops": [["noise", PackedFloat32Array([x])[0], PackedFloat32Array([y])[0], octaves, falloff, scl, 1.0]]}

# BasicGenerator.pass(Intc2) (N2725, BasicGenerator.java:331-340):
# callback-result tokens applied per tile in row-major
# order; floor and overlay writes are unconditional, the
# block write fires only when the callback changed it.
static func source_basic_generator_pass_state(width: int, height: int, floor: Array, block: Array, overlay: Array, result_floor: Array, result_block: Array, result_overlay: Array) -> Dictionary:
	var out_floor: Array = floor.duplicate()
	var out_block: Array = block.duplicate()
	var out_overlay: Array = overlay.duplicate()
	var block_sets: int = 0
	for i in range(width * height):
		out_floor[i] = result_floor[i]
		if result_block[i] != block[i]:
			out_block[i] = result_block[i]
			block_sets += 1
		out_overlay[i] = result_overlay[i]
	return {"floor": out_floor, "block": out_block, "overlay": out_overlay, "block_sets": block_sets}

# BasicGenerator.nearWall(int, int) (N2689, BasicGenerator.java:343-351):
# d8 neighbours only, center never checked; a missing
# frame key models tiles.get returning null and is
# skipped. Frame tiles dict keyed "x,y" to block token.
static func source_basic_generator_near_wall_state(tiles: Dictionary, x: int, y: int, air_block: String) -> Dictionary:
	for p in [[1, 0], [1, 1], [0, 1], [-1, 1], [-1, 0], [-1, -1], [0, -1], [1, -1]]:
		var key := str(x + p[0]) + "," + str(y + p[1])
		if tiles.has(key) and tiles[key] != air_block:
			return {"near_wall": true}
	return {"near_wall": false}

# BasicGenerator.nearAir(int, int) (N2689, BasicGenerator.java:353-361):
# d4 cardinal neighbours only; diagonals, the center,
# and missing (null) neighbours never count as air.
static func source_basic_generator_near_air_state(tiles: Dictionary, x: int, y: int, air_block: String) -> Dictionary:
	for p in [[1, 0], [0, 1], [-1, 0], [0, -1]]:
		var key := str(x + p[0]) + "," + str(y + p[1])
		if tiles.has(key) and tiles[key] == air_block:
			return {"near_air": true}
	return {"near_air": false}

# BasicGenerator.removeWall(int, int, int, Boolf) (N2689,
# BasicGenerator.java:363-371): predicate as block-token
# set. Mathf.within is STRICT dist2 < rad*rad, so the
# axis tile at distance exactly rad survives and rad 0
# removes nothing. Returns a new dict; input unmutated.
static func source_basic_generator_remove_wall_state(tiles: Dictionary, width: int, height: int, cx: int, cy: int, rad: int, pred_blocks: Array, air_block: String) -> Dictionary:
	var out: Dictionary = tiles.duplicate()
	for x in range(-rad, rad + 1) if rad >= 0 else []:
		for y in range(-rad, rad + 1):
			var wx: int = cx + x
			var wy: int = cy + y
			if wx >= 0 and wy >= 0 and wx < width and wy < height and x * x + y * y < rad * rad:
				var key := str(wx) + "," + str(wy)
				if out.has(key) and pred_blocks.has(out[key]):
					out[key] = air_block
	return {"tiles": out}

# BasicGenerator.near(int, int, int, Block) (N2689,
# BasicGenerator.java:377-390): strict radius as in
# removeWall -- rad 1 matches only the center, rad 0
# and negative rad match nothing.
static func source_basic_generator_near_block_state(tiles: Dictionary, width: int, height: int, cx: int, cy: int, rad: int, block: String) -> Dictionary:
	for x in range(-rad, rad + 1) if rad >= 0 else []:
		for y in range(-rad, rad + 1):
			var wx: int = cx + x
			var wy: int = cy + y
			if wx >= 0 and wy >= 0 and wx < width and wy < height and x * x + y * y < rad * rad:
				var key := str(wx) + "," + str(wy)
				if tiles.has(key) and tiles[key] == block:
					return {"near_block": true}
	return {"near_block": false}

# BasicGenerator.decoration(float) (N2786,
# BasicGenerator.java:392-405): blocking d4
# neighbour returns before chance; then chance,
# surface and air block, in that order.
static func source_basic_generator_decoration_state(width: int, height: int, block: Array, floor_decoration: Array, has_surface: Array, air_block: String, _chance: float, chance_result: Array, near_block: Array) -> Dictionary:
	var out_block: Array = block.duplicate()
	var visited: Array = []
	var chance_evaluated: int = 0
	var near_checked: int = 0
	for x in range(width) if width > 0 else []:
		for y in range(height) if height > 0 else []:
			visited.append([x, y])
			var idx: int = y * width + x
			var blocked: bool = false
			for i in range(4):
				near_checked += 1
				var near: Variant = near_block[idx][i]
				if near != null and near != air_block:
					blocked = true
					break
			if blocked:
				continue
			chance_evaluated += 1
			if chance_result[idx] and has_surface[idx] and out_block[idx] == air_block:
				out_block[idx] = floor_decoration[idx]
	return {"block": out_block, "visited": visited, "chance_evaluated": chance_evaluated, "near_checked": near_checked}

# BasicGenerator.blend(Block, Block, float) (N2717,
# BasicGenerator.java:407-423): live row-major scan, source
# when floor or block equals the floor block, neighbours
# with dist2 <= radius*radius (inclusive) become dest.
static func source_basic_generator_blend_state(width: int, height: int, floor: Array, block: Array, floor_block: String, dest_floor: String, radius: float) -> Dictionary:
	var out_floor: Array = floor.duplicate()
	var r2: float = PackedFloat32Array([radius * radius])[0]
	var cap: int = ceili(radius)
	if cap >= 0:
		for y in range(height):
			for x in range(width):
				var i: int = y * width + x
				if out_floor[i] == floor_block or block[i] == floor_block:
					for cx in range(-cap, cap + 1):
						for cy in range(-cap, cap + 1):
							if cx * cx + cy * cy <= r2:
								var nx: int = x + cx
								var ny: int = y + cy
								if nx >= 0 and ny >= 0 and nx < width and ny < height and out_floor[ny * width + nx] != floor_block:
									out_floor[ny * width + nx] = dest_floor
	return {"floor": out_floor}

# BasicGenerator.brush(Seq, int) (N2689, BasicGenerator.java:431-433):
# threads the same-slice erase over every path entry in
# order, duplicates included; empty path is a no-op.
static func source_basic_generator_brush_state(tiles: Dictionary, width: int, height: int, path: Array, rad: int, air_block: String) -> Dictionary:
	var out: Dictionary = tiles.duplicate()
	for entry in path:
		out = source_basic_generator_erase_state(out, width, height, entry[0], entry[1], rad, air_block)["tiles"]
	return {"tiles": out}

# BasicGenerator.erase(int, int, int) (N2689,
# BasicGenerator.java:435-442): every in-bounds tile
# inside the strict radius becomes air. Returns a new
# dict; input unmutated, no keys added out of bounds.
static func source_basic_generator_erase_state(tiles: Dictionary, width: int, height: int, cx: int, cy: int, rad: int, air_block: String) -> Dictionary:
	var out: Dictionary = tiles.duplicate()
	for x in range(-rad, rad + 1) if rad >= 0 else []:
		for y in range(-rad, rad + 1):
			var wx: int = cx + x
			var wy: int = cy + y
			if wx >= 0 and wy >= 0 and wx < width and wy < height and x * x + y * y < rad * rad:
				var key := str(wx) + "," + str(wy)
				if out.has(key):
					out[key] = air_block
	return {"tiles": out}

# BasicGenerator.pathfind(...) (N2767,
# BasicGenerator.java:447-449): Astar delegate;
# the passable predicate is darkness <= 1 per
# tile, computed here over the tile descriptors.
# Heuristics and the Astar result pass through by
# identity; Astar itself is not ported. Between
# erase and trimDark (451) in Java order.
static func source_basic_generator_pathfind_state(start_x: int, start_y: int, end_x: int, end_y: int, tile_heuristic: Variant, distance_heuristic: Variant, tiles: Array, astar_result: Variant) -> Dictionary:
	var passable: Array = []
	for tile in tiles:
		passable.append(float(tile.get("darkness", 0.0)) <= 1.0)
	return {"ops": [["astar_pathfind", start_x, start_y, end_x, end_y, tile_heuristic, distance_heuristic, "darkness<=1"]], "path": astar_result, "passable": passable}

# BasicGenerator.trimDark() (N2717, BasicGenerator.java:451-459):
# darkness values precomputed in a dict keyed "x,y" (missing
# means 0, out-of-bounds neighbours included); own or d4
# neighbour darkness strictly above 0 makes the tile wall.
static func source_basic_generator_trim_dark_state(width: int, height: int, block: Array, wall: Array, darkness: Dictionary) -> Dictionary:
	var out_block: Array = block.duplicate()
	var d4: Array = [[1, 0], [0, 1], [-1, 0], [0, -1]]
	for y in range(height):
		for x in range(width):
			var any: bool = darkness.get(str(x) + "," + str(y), 0.0) > 0
			for d in range(4):
				if any:
					break
				any = darkness.get(str(x + d4[d][0]) + "," + str(y + d4[d][1]), 0.0) > 0
			if any:
				out_block[y * width + x] = wall[y * width + x]
	return {"block": out_block}

# BasicGenerator.inverseFloodFill(Tile) (N2717,
# BasicGenerator.java:464-487): LIFO stack flood through air
# from the start tile (marked used regardless of its block);
# unreached air tiles become their wall token.
static func source_basic_generator_inverse_flood_fill_state(width: int, height: int, block: Array, wall: Array, air_block: String, start_x: int, start_y: int) -> Dictionary:
	var used: Array = []
	for i in range(width * height):
		used.append(false)
	var stack: Array = [[start_x, start_y]]
	var d4: Array = [[1, 0], [0, 1], [-1, 0], [0, -1]]
	while not stack.is_empty():
		var pos: Array = stack.pop_back()
		var x: int = pos[0]
		var y: int = pos[1]
		used[y * width + x] = true
		for d in range(4):
			var nx: int = x + d4[d][0]
			var ny: int = y + d4[d][1]
			if nx >= 0 and ny >= 0 and nx < width and ny < height:
				var child: int = ny * width + nx
				if block[child] == air_block and not used[child]:
					used[child] = true
					stack.append([nx, ny])
	var out_block: Array = block.duplicate()
	for i in range(width * height):
		if not used[i] and out_block[i] == air_block:
			out_block[i] = wall[i]
	return {"block": out_block}

# BaseGenerator.getDifficultyWall(int, float)
# (N2767, BaseGenerator.java:33-40): select
# vanilla shown walls of the requested size that
# are not insulated, not doors and on the current
# planet (flags precomputed per block), stable
# sort by build_time, then getFrac at
# difficulty * 0.91 -- empty selection gives a
# null wall, the index truncates toward zero and
# clamps into range, NaN difficulty indexes 0
# like the Java int cast. Input not mutated.
static func source_base_generator_get_difficulty_wall_state(size: int, difficulty: float, blocks: Array) -> Dictionary:
	var selected: Array = []
	for block in blocks:
		if bool(block.get("is_wall", false)) and bool(block.get("is_vanilla", false)) and int(block.get("size", 0)) == size and not bool(block.get("insulated", false)) and str(block.get("build_visibility", "")) == "shown" and not bool(block.get("is_door", false)) and bool(block.get("on_planet", false)):
			selected.append(block)
	var i: int = 1
	while i < selected.size():
		var key: Variant = selected[i]
		var j: int = i - 1
		while j >= 0 and float(selected[j].get("build_time", 0.0)) > float(key.get("build_time", 0.0)):
			selected[j + 1] = selected[j]
			j -= 1
		selected[j + 1] = key
		i += 1
	var names: Array = []
	for block in selected:
		names.append(str(block.get("name", "")))
	var frac: float = difficulty * 0.91
	if selected.is_empty():
		return {"wall": null, "selected": names, "index": -1, "frac": frac}
	var raw: int = 0 if is_nan(frac) else int(frac * float(selected.size()))
	var index: int = clampi(raw, 0, selected.size() - 1)
	return {"wall": names[index], "selected": names, "index": index, "frac": frac}

# BaseGenerator.generate(Tiles, Seq, Tile, Team,
# Sector, float) (N2832, BaseGenerator.java:
# 42-172): entity/chance-value descriptor --
# tiles/cores stored before the empty-schematics
# early return (no seed ops then); chance and
# range results precomputed per tile, evaluated
# in Java short-circuit order and recorded as
# chance ops; wall angle 70 strict-greater skip,
# payload neighbours abort the small-wall tile,
# large walls need 3 of 4, path clear skips
# tiles within coreDst entirely. Rand/Astar not
# ported. After getDifficultyWall (33), before
# postGenerate (174) in Java order.
static func source_base_generator_generate_sector_state(tiles: Variant, cores: Array, spawn: Variant, team: Variant, sector_id: int, difficulty: float, bases_cores_empty: bool, core_parts: Array, items: Array, pass_tiles: Array, wall: Variant, wall_large: Variant, wall_tiles: Array, large_wall_tiles: Array, path_tiles: Array) -> Dictionary:
	if bases_cores_empty:
		return {"ops": [], "returned_early": true, "passes": 0, "base_chance": 0.0, "resource_chance": 0.0, "non_resource_chance": 0.0, "wall_angle": 70, "core_dst": 80.0}
	var ops: Array = [["set_seed", sector_id], ["next_double"]]
	var diff32: float = PackedFloat32Array([difficulty])[0]
	var base_chance: float = PackedFloat32Array([0.7 + (2.1 - 0.7) * diff32])[0]
	var resource_chance: float = 0.5 * base_chance
	var non_resource_chance: float = 0.002 * base_chance
	var passes: int = 1 if diff32 < 0.4 else 3 if diff32 < 0.8 else 5
	ops.append(["get_difficulty_wall", 1, diff32])
	ops.append(["get_difficulty_wall", 2, diff32])
	for i in range(cores.size()):
		var core: Dictionary = cores[i]
		ops.append(["clear_overlay", core.get("id")])
		var frac: float = PackedFloat32Array([(diff32 + PackedFloat32Array([float(core_parts[i].get("range_result", 0.0))])[0]) / 1.4])[0]
		ops.append(["place_loadout", core_parts[i].get("schematic"), frac, core.get("x"), core.get("y"), team, false])
		for item in items:
			ops.append(["items_add", core.get("id"), item, core.get("item_capacity")])
	for pass_index in range(passes):
		for tile in pass_tiles[pass_index]:
			if not bool(tile.get("always_replace", false)):
				continue
			var group: bool = tile.get("overlay_item_drop") != null
			if not group and tile.get("drop") != null:
				ops.append(["chance", "drop", non_resource_chance])
				group = bool(tile.get("chance_drop", false))
			if not group and tile.get("liquid_drop") != null:
				ops.append(["chance", "liquid", non_resource_chance * 2.0])
				group = bool(tile.get("chance_liquid", false))
			var cond: bool = false
			if group:
				ops.append(["chance", "resource", resource_chance])
				cond = bool(tile.get("chance_resource", false))
			if cond:
				var resource: Variant = tile.get("drop") if tile.get("drop") != null else tile.get("liquid_drop")
				ops.append(["for_resource", resource])
				if not bool(tile.get("parts_empty", false)):
					var part_frac: float = PackedFloat32Array([diff32 + PackedFloat32Array([float(tile.get("part_range", 0.0))])[0]])[0]
					ops.append(["try_place", tile.get("part"), part_frac, tile.get("x"), tile.get("y"), team])
			else:
				ops.append(["chance", "else", non_resource_chance])
				if bool(tile.get("chance_else", false)):
					ops.append(["try_place", tile.get("else_part"), PackedFloat32Array([float(tile.get("else_random", 0.0))])[0], tile.get("x"), tile.get("y"), team])
	for tile in wall_tiles:
		if not bool(tile.get("always_replace", false)):
			continue
		var blocked: bool = false
		for neighbor in tile.get("neighbors_d4", []):
			if neighbor != null and bool(neighbor.get("is_payload", false)):
				blocked = true
				break
		if blocked:
			continue
		var any: bool = false
		for neighbor in tile.get("neighbors_d8", []):
			if neighbor == null:
				continue
			if float(neighbor.get("angle_dist", 0.0)) > 70.0:
				continue
			if bool(neighbor.get("team_match", false)) and not bool(neighbor.get("is_wall", false)) and not bool(neighbor.get("is_shock_mine", false)):
				any = true
				break
		if any:
			ops.append(["set_block", tile.get("id"), wall, team])
	for tile in large_wall_tiles:
		var walls: int = 0
		var valid: bool = true
		for cell in tile.get("cells", []):
			if cell == null or int(cell.get("size", 0)) != 1 or (not bool(cell.get("is_wall_block", false)) and not bool(cell.get("always_replace", false))):
				valid = false
				break
			if bool(cell.get("is_wall_block", false)):
				walls += 1
		if valid and walls >= 3:
			ops.append(["set_block", tile.get("id"), wall_large, team])
	for i in range(cores.size()):
		ops.append(["pathfind", cores[i].get("id"), spawn, 80.0])
		for tile in path_tiles[i]:
			if bool(tile.get("within", false)):
				continue
			if bool(tile.get("team_wave", false)):
				ops.append(["set_block", tile.get("id"), "air"])
			for neighbor in tile.get("neighbors_d8", []):
				if neighbor != null and bool(neighbor.get("team_wave", false)):
					ops.append(["set_block", neighbor.get("id"), "air"])
	return {"ops": ops, "returned_early": false, "passes": passes, "base_chance": base_chance, "resource_chance": resource_chance, "non_resource_chance": non_resource_chance, "wall_angle": 70, "core_dst": 80.0}

# BaseGenerator.postGenerate() (N2767,
# BaseGenerator.java:174-187): null tiles return
# early; otherwise visited order over tile
# descriptors -- center tiles of the wave team
# only: power nodes configure with an empty
# point array then placed, batteries get power
# status 1 on a copy. Input not mutated.
static func source_base_generator_post_generate_state(tiles_present: bool, tiles: Array, wave_team: Variant) -> Dictionary:
	if not tiles_present:
		return {"ops": [], "tiles": [], "returned_early": true}
	var ops: Array = []
	var out_tiles: Array = []
	for tile in tiles:
		var copy: Dictionary = tile.duplicate()
		if bool(tile.get("is_center", false)) and tile.get("team") == wave_team:
			if str(tile.get("block_kind", "")) == "power_node":
				ops.append(["configure_any", tile.get("id"), []])
				ops.append(["placed", tile.get("id")])
			elif str(tile.get("block_kind", "")) == "battery":
				copy["power_status"] = 1.0
				ops.append(["set_power_status", tile.get("id"), 1.0])
		out_tiles.append(copy)
	return {"ops": ops, "tiles": out_tiles, "returned_early": false}

# BaseGenerator.pass(Cons<Tile>) (N2749,
# BaseGenerator.java:189-192): circle of radius
# 180 around the first core; the circle clamps
# to the world dims (Tile.circle) with within
# STRICT, dx-outer/dy-inner, and each visited
# coord goes through tiles.getn against the
# separate tiles dims -- out of bounds throws
# mid-walk keeping the visited prefix. Empty
# cores throws like Seq.first. After
# BasicGenerator.inverseFloodFill in this file.
static func source_base_generator_pass_state(cores: Array, world_width: int, world_height: int, tiles_width: int, tiles_height: int) -> Dictionary:
	if cores.is_empty():
		return {"visited": [], "count": 0, "throws": true}
	var core: Array = cores[0]
	var cx: int = core[0]
	var cy: int = core[1]
	var visited: Array = []
	for x in range(maxi(cx - 180, 0), mini(cx + 180, world_width - 1) + 1):
		for y in range(maxi(cy - 180, 0), mini(cy + 180, world_height - 1) + 1):
			if (x - cx) * (x - cx) + (y - cy) * (y - cy) < 180 * 180:
				if x < 0 or x >= tiles_width or y < 0 or y >= tiles_height:
					return {"visited": visited, "count": visited.size(), "throws": true}
				visited.append([x, y])
	return {"visited": visited, "count": visited.size(), "throws": false}

# BaseGenerator.tryPlace(BasePart, int, int,
# Team, Rand) (N2767, BaseGenerator.java:
# 198-200): delegate to the 6-arg overload with
# a null position consumer; part/team/rand pass
# through by identity, Rand is not ported. The
# 6-arg body is not ported here. Between pass
# (189) and set (275) in Java order.
static func source_base_generator_try_place_state(part: Variant, x: int, y: int, team: Variant, rand: Variant, delegate_result: bool) -> Dictionary:
	return {"ops": [["try_place", part, x, y, team, rand, null]], "result": delegate_result}

# BaseGenerator.tryPlace(BasePart, int, int, Team,
# Rand, Intc2) (N2832, BaseGenerator.java:
# 206-273): entity/chance-value descriptor --
# rotation precomputed (Rand not ported), axis
# truncates half dims, center rotates CCW around
# axis, corner truncates toward zero; validation
# skipped under insanity, oil-extractor rule is
# sum <= 0.001 only when not taken; posc fires
# only after validation; drill ore set skips
# null placed tiles before the random neighbour;
# place uses int-divided half result dims, then
# matching drill builds fill with the required
# item. After tryPlace 5-arg (198), before set
# (275) in Java order.
static func source_base_generator_try_place_cons_state(part: Dictionary, x: int, y: int, team: Variant, rotation: int, result_tiles: Array, insanity: bool, posc_present: bool) -> Dictionary:
	var axis_x: int = int(float(part.get("schematic_width", 0)) / 2.0)
	var axis_y: int = int(float(part.get("schematic_height", 0)) / 2.0)
	var ops: Array = [["rotate", part.get("schematic"), rotation]]
	var rad: float = deg_to_rad(float(rotation * 90))
	var vx: float = float(part.get("center_x", 0)) - float(axis_x)
	var vy: float = float(part.get("center_y", 0)) - float(axis_y)
	var rotator_x: float = float(axis_x) + vx * cos(rad) - vy * sin(rad)
	var rotator_y: float = float(axis_y) + vx * sin(rad) + vy * cos(rad)
	var cx: int = x - int(rotator_x)
	var cy: int = y - int(rotator_y)
	if not insanity:
		for tile in result_tiles:
			var real_x: int = int(tile.get("x", 0)) + cx
			var real_y: int = int(tile.get("y", 0)) + cy
			ops.append(["is_taken", tile.get("block"), real_x, real_y, bool(tile.get("is_taken", false))])
			if bool(tile.get("is_taken", false)):
				return {"ops": ops, "result": false, "cx": cx, "cy": cy, "rotation": rotation, "axis": [axis_x, axis_y], "rotator": [rotator_x, rotator_y]}
			if bool(tile.get("is_oil_extractor", false)):
				ops.append(["oil_sum", tile.get("block"), real_x, real_y, float(tile.get("oil_sum", 0.0))])
				if float(tile.get("oil_sum", 0.0)) <= 0.001:
					return {"ops": ops, "result": false, "cx": cx, "cy": cy, "rotation": rotation, "axis": [axis_x, axis_y], "rotator": [rotator_x, rotator_y]}
	if posc_present:
		for tile in result_tiles:
			ops.append(["posc", int(tile.get("x", 0)) + cx, int(tile.get("y", 0)) + cy])
	if bool(part.get("required_is_item", false)):
		for tile in result_tiles:
			if not bool(tile.get("is_drill", false)):
				continue
			if insanity and bool(tile.get("is_taken_again", false)):
				continue
			for entry in tile.get("iterate_taken", []):
				if bool(entry.get("placed_null", false)):
					continue
				if bool(entry.get("placed_has_surface", false)):
					ops.append(["set", entry.get("placed_id"), part.get("required_item")])
				if bool(entry.get("rand_has_surface", false)):
					ops.append(["set", entry.get("rand_id"), part.get("required_item")])
	ops.append(["place", cx + int(part.get("result_width", 0)) / 2, cy + int(part.get("result_height", 0)) / 2, team, false])
	if bool(part.get("required_is_item", false)):
		for tile in result_tiles:
			if bool(tile.get("is_drill", false)) and bool(tile.get("build_present", false)) and bool(tile.get("build_block_matches", false)):
				ops.append(["items_add", tile.get("build_id"), part.get("required_item"), tile.get("build_item_capacity")])
	return {"ops": ops, "result": true, "cx": cx, "cy": cy, "rotation": rotation, "axis": [axis_x, axis_y], "rotator": [rotator_x, rotator_y]}

# BaseGenerator.set(Tile, Item) (N2749,
# BaseGenerator.java:275-281): ores map wins
# over oreFloors; containsKey is key-presence,
# so a null mapped value still sets null.
# After pass (189) in Java order.
static func source_base_generator_set_state(item: String, ores: Dictionary, ore_floors: Dictionary) -> Dictionary:
	if ores.has(item):
		return {"ops": [["set_overlay", ores[item]]]}
	if ore_floors.has(item):
		return {"ops": [["set_floor", ore_floors[item]]]}
	return {"ops": []}

# BaseGenerator.isTaken(Block, int, int)
# (N2794, BaseGenerator.java:283-299):
# enemy-core radius query short-circuits;
# otherwise the padded footprint scan,
# dx outer / dy inner, first overlap
# wins. Query result and overlap set are
# precomputed descriptors; tilesize is
# handed in. After set (275), before
# overlaps (301) in Java order.
static func source_base_generator_is_taken_state(block_size: int, block_offset: float, x: int, y: int, tilesize: int, enemy_core_within: bool, enemy_core_build_radius: float, overlaps: Array) -> Dictionary:
	var center_x: float = x * tilesize + block_offset
	var center_y: float = y * tilesize + block_offset
	var radius: float = enemy_core_build_radius + tilesize
	var ops: Array = [["any_enemy_cores_within", center_x, center_y, radius]]
	if enemy_core_within:
		return {"is_taken": true, "visited": [], "center_x": center_x, "center_y": center_y, "radius": radius, "ops": ops}
	var offsetx: int = -(block_size - 1) / 2
	var offsety: int = -(block_size - 1) / 2
	var pad: int = 1
	var visited: Array = []
	for dx in range(-pad, block_size + pad):
		for dy in range(-pad, block_size + pad):
			var tile: Array = [dx + offsetx + x, dy + offsety + y]
			visited.append(tile)
			if overlaps.has(tile):
				return {"is_taken": true, "visited": visited, "center_x": center_x, "center_y": center_y, "radius": radius, "ops": ops}
	return {"is_taken": false, "visited": visited, "center_x": center_x, "center_y": center_y, "radius": radius, "ops": ops}


# BaseGenerator.overlaps(int, int) (N2749,
# BaseGenerator.java:301-305): missing tile or
# non-alwaysReplace block overlaps without
# evaluating darkness; otherwise the
# precomputed getDarkness value must be
# strictly positive. After set (275).
static func source_base_generator_overlaps_state(tiles: Dictionary, width: int, height: int, x: int, y: int, darkness: float) -> Dictionary:
	var tile: Variant = null
	if x >= 0 and x < width and y >= 0 and y < height:
		tile = tiles.get(str(x) + "," + str(y), null)
	if tile == null or not bool(tile.get("always_replace", false)):
		return {"overlaps": true, "darkness_evaluated": false}
	return {"overlaps": darkness > 0.0, "darkness_evaluated": true}

# BlankPlanetGenerator.generate(Tiles, Sector, WorldParams)
# (N2785, BlankPlanetGenerator.java:16-24): stores tiles
# and sector by identity, seeds rand with
# sec.id + params.seedOffset + baseSeed computed here,
# fills the tiles, then delegates to generate(tiles,
# params) as an op carrying params by identity. Tiles
# descriptor frame confirmed by main thread at N2785
# numbering (2026-12-15); neither callee body is ported
# or quoted. Appended after the BaseGenerator family.
static func source_blank_planet_generator_generate_state(tiles: Variant, sector: Variant, params: Variant, sector_id: int, seed_offset: int, base_seed: int) -> Dictionary:
	return {"tiles": tiles, "sector": sector, "seed": sector_id + seed_offset + base_seed, "ops": [["tiles_fill", tiles], ["generate", tiles, params]]}

# SerpuloPlanetGenerator.postGenerate (N2787,
# SerpuloPlanetGenerator.java:745-754): enemy
# base gate, base generator op first, waves
# descriptor only at exactly zero ground
# spawns. Appended at end of file.
static func source_serpulo_planet_generator_post_generate_state(tiles: Variant, has_enemy_base: bool, ground_spawns: int, threat: float, sector_id: int, attack_mode: bool) -> Dictionary:
	var ops: Array = []
	var spawns_set: bool = false
	if has_enemy_base:
		ops.append(["basegen_post_generate"])
		if ground_spawns == 0:
			ops.append(["waves_generate", threat, sector_id, attack_mode, true, false])
			spawns_set = true
	return {"tiles": tiles, "ops": ops, "spawns_set": spawns_set}

# WorldGenerator.postGenerate(Tiles) (N2830,
# WorldGenerator.java:9): empty interface default;
# tiles must not be modified here. Tiles identity
# passthrough (null included), ops always a fresh
# empty Array. Appended at end of file.
static func source_world_generator_post_generate_state(tiles: Variant) -> Dictionary:
	return {"ops": [], "tiles": tiles}

# FileMapGenerator.generate(Tiles, WorldParams)
# (N2831, FileMapGenerator.java:65-149): null map
# throws verbatim; load sequence, core override /
# center-core branches and items short-circuit as
# descriptor ops; no core throws verbatim and
# state.map stays unset.
static func source_file_map_generator_generate_state(map_present: bool, map_file: String, sector_present: bool, core_position_override: int, tiles: Array, cores_empty: bool, default_core: String, current_core_block: String, add_starting_items: bool, planet_allow_launch_loadout: bool, sector_allow_launch_loadout: bool) -> Dictionary:
	if not map_present:
		return {"ops": [], "any_cores": false, "core_type_to_use": null, "threw": "Generator has null map, cannot be used.", "state_map_set": false, "planet_evaluated": false}
	var ops: Array = [["set_generating", false], ["saveio_load", map_file, sector_present, true], ["set_generating", true]]
	if sector_present:
		ops.append(["restore_sector"])
	var core_type_to_use: Variant = default_core if cores_empty else current_core_block
	var any_cores: bool = false
	var planet_evaluated: bool = false
	for tile in tiles:
		if tile.get("overlay_spawn"):
			ops.append(["geometry_circle", tile.get("x"), tile.get("y"), 10])
			if tile.get("overlay_item_drop"):
				ops.append(["clear_overlay", tile.get("x"), tile.get("y")])
		if core_position_override != 0 and sector_present:
			if int(tile.get("pos")) == core_position_override:
				if sector_allow_launch_loadout:
					ops.append(["place_launch_loadout", tile.get("x"), tile.get("y")])
				else:
					ops.append(["set_block", tile.get("x"), tile.get("y"), core_type_to_use])
				any_cores = true
				var items: bool = add_starting_items
				if not items:
					planet_evaluated = true
					items = not planet_allow_launch_loadout
				if items:
					ops.append(["items_clear_add_loadout", tile.get("x"), tile.get("y")])
			elif tile.get("build_is_core") and tile.get("team_default") and int(tile.get("build_pos")) != core_position_override:
				ops.append(["remove_tile", tile.get("x"), tile.get("y")])
		elif tile.get("is_center") and tile.get("block_is_core") and tile.get("team_default") and not any_cores:
			if sector_present and sector_allow_launch_loadout:
				ops.append(["place_launch_loadout", tile.get("x"), tile.get("y")])
			any_cores = true
			var items2: bool = add_starting_items
			if not items2:
				planet_evaluated = true
				items2 = not planet_allow_launch_loadout
			if items2:
				ops.append(["items_clear_add_loadout", tile.get("x"), tile.get("y")])
	if not any_cores:
		return {"ops": ops, "any_cores": false, "core_type_to_use": core_type_to_use, "threw": "All maps must have a core.", "state_map_set": false, "planet_evaluated": planet_evaluated}
	ops.append(["state_map_set"])
	return {"ops": ops, "any_cores": true, "core_type_to_use": core_type_to_use, "threw": null, "state_map_set": true, "planet_evaluated": planet_evaluated}
