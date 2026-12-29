extends RefCounted
class_name SourceUnitTypeState

const source_generated_class_runtime := preload("res://src/game/SourceGeneratedClassRuntime.gd")
const source_runtime_owner_registry := preload("res://src/game/SourceRuntimeOwnerRegistry.gd")
const source_text := preload("res://src/game/SourceUnitTypeSourceTextState.gd")
const source_content_registry_runtime_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")

static func _generated_call(generated_method: String, generated_args: Array) -> Variant:
	return source_generated_class_runtime.call_java_method("res://src/generated/classes/mindustry/type/UnitType.gd", generated_method, generated_args, null)

static func create_controller_state(controller_get: Callable, unit: Variant) -> Dictionary:
	var missing: Array = []
	if not controller_get.is_valid():
		missing.append("controller_get")
	if not missing.is_empty():
		return {
			source_text.SOURCE_UNIT_TYPE_SOURCE_OWNER_KEY: source_runtime_owner_registry.PORT_GAME_SOURCE_UNIT_TYPE_CREATE_CONTROLLER_STATE,
			source_text.SOURCE_UNIT_TYPE_SOURCE_KEY: source_text.SOURCE_UNIT_TYPE_SOURCE,
			source_text.SOURCE_UNIT_TYPE_METHOD_KEY: source_text.SOURCE_UNIT_TYPE_CREATE_CONTROLLER_METHOD,
			source_text.SOURCE_UNIT_TYPE_CALL_KEY: source_text.SOURCE_UNIT_TYPE_CREATE_CONTROLLER_CALL,
			source_text.SOURCE_UNIT_TYPE_UNIT_KEY: unit,
			source_text.SOURCE_UNIT_TYPE_DEFERRED_KEY: true,
			source_text.SOURCE_UNIT_TYPE_MISSING_DEPENDENCIES_KEY: missing,
		}
	return {
		source_text.SOURCE_UNIT_TYPE_SOURCE_OWNER_KEY: source_runtime_owner_registry.PORT_GAME_SOURCE_UNIT_TYPE_CREATE_CONTROLLER_STATE,
		source_text.SOURCE_UNIT_TYPE_SOURCE_KEY: source_text.SOURCE_UNIT_TYPE_SOURCE,
		source_text.SOURCE_UNIT_TYPE_METHOD_KEY: source_text.SOURCE_UNIT_TYPE_CREATE_CONTROLLER_METHOD,
		source_text.SOURCE_UNIT_TYPE_CALL_KEY: source_text.SOURCE_UNIT_TYPE_CREATE_CONTROLLER_CALL,
		source_text.SOURCE_UNIT_TYPE_UNIT_KEY: unit,
		source_text.SOURCE_UNIT_TYPE_CONTROLLER_KEY: controller_get.call(unit),
		source_text.SOURCE_UNIT_TYPE_DEFERRED_KEY: false,
		source_text.SOURCE_UNIT_TYPE_MISSING_DEPENDENCIES_KEY: [],
	}

# UnitType.create(Team) (N2783, UnitType.java:554-570):
# entity-descriptor frame confirmed 2026-12-15; ops in
# Java order, command only for CommandAI + non-null
# default, elevation flying ? 1 : 0, heal always,
# lifetime only for TimedKillc.
static func source_unit_type_create_state(type_desc: Dictionary, team: Variant, unit: Dictionary) -> Dictionary:
	var ops: Array = []
	unit["team"] = team
	ops.append({"op": "set_team", "team": team})
	ops.append({"op": "set_type", "type": type_desc})
	var command_assigned: bool = false
	if unit.get("controller_is_command_ai") and type_desc.get("default_command") != null:
		unit["command"] = type_desc.get("default_command")
		ops.append({"op": "set_command", "command": type_desc.get("default_command")})
		command_assigned = true
	for ability in unit.get("abilities", []):
		ops.append({"op": "ability_created", "ability": ability})
	var elevation: float = 1.0 if type_desc.get("flying") else 0.0
	unit["elevation"] = elevation
	ops.append({"op": "heal"})
	if unit.get("is_timed_kill"):
		ops.append({"op": "set_lifetime", "lifetime": type_desc.get("lifetime")})
	return {"unit": unit, "ops": ops, "elevation": elevation, "command_assigned": command_assigned}

# UnitType.spawn(Team, float, float, float,
# Cons<Unit>) (N2800, UnitType.java:573-605): the
# offset needs segmentUnits > 1 and a Segmentc
# sample, the chain needs segmentUnits > 1 and a
# Segmentc out; the loop creates segmentUnits extra
# units behind the head, end type only on the last
# iteration, cons called for head and each segment.
# After create (554) and before the spawn delegates
# (607) in Java order.
static func source_unit_type_spawn_cons_state(type_desc: Dictionary, team: Variant, x: float, y: float, rotation: float, cons: Variant, sample_is_segmentc: bool, out_is_segmentc: bool, units: Array) -> Dictionary:
	var segment_units: int = int(type_desc.get("segment_units", 1))
	var segment_spacing: float = float(type_desc.get("segment_spacing", 0.0))
	var offset_x: float = 0.0
	var offset_y: float = 0.0
	if segment_units > 1 and sample_is_segmentc:
		var offset: Vector2 = Vector2(cos(deg_to_rad(rotation)), sin(deg_to_rad(rotation))) * (segment_spacing * segment_units / 2.0)
		offset_x = offset.x
		offset_y = offset.y
	var ops: Array = []
	var spawned: Array = []
	var out: Dictionary = units[0]
	out["type"] = type_desc
	out["team"] = team
	out["rotation"] = rotation
	out["x"] = x + offset_x
	out["y"] = y + offset_y
	spawned.append(out)
	ops.append({"op": "create", "type": type_desc, "team": team, "unit": out})
	ops.append({"op": "set", "unit": out, "x": out.get("x"), "y": out.get("y"), "rotation": rotation})
	ops.append({"op": "add", "unit": out})
	if cons != null:
		ops.append({"op": "cons_get", "unit": out})
	if segment_units > 1 and out_is_segmentc:
		var last: Dictionary = out
		var seg_type: Variant = type_desc.get("segment_unit") if type_desc.get("segment_unit") != null else type_desc
		for i in range(segment_units):
			var next_type: Variant = type_desc.get("segment_end_unit") if i == segment_units - 1 and type_desc.get("segment_end_unit") != null else seg_type
			var next: Dictionary = units[i + 1]
			var back: Vector2 = Vector2(cos(deg_to_rad(rotation)), sin(deg_to_rad(rotation))) * (segment_spacing * (i + 1))
			next["type"] = next_type
			next["team"] = team
			next["x"] = x - back.x + offset_x
			next["y"] = y - back.y + offset_y
			next["rotation"] = rotation
			spawned.append(next)
			ops.append({"op": "create", "type": next_type, "team": team, "unit": next})
			ops.append({"op": "set", "unit": next, "x": next.get("x"), "y": next.get("y"), "rotation": rotation})
			ops.append({"op": "add", "unit": next})
			ops.append({"op": "add_child", "parent": last, "child": next})
			if cons != null:
				ops.append({"op": "cons_get", "unit": next})
			last = next
	return {"unit": out, "units": spawned, "ops": ops, "offset_x": offset_x, "offset_y": offset_y}

# UnitType.spawn(Team, float, float, float) (N2783,
# UnitType.java:607-609): delegates to the Cons
# overload with a null cons (descriptor op; that
# callee is not slotted here).
static func source_unit_type_spawn_rotation_state(team: Variant, x: float, y: float, rotation: float) -> Dictionary:
	return {"team": team, "x": x, "y": y, "rotation": rotation, "cons": null, "chain": ["spawn_rotation"], "delegate_op": {"op": "spawn_cons", "team": team, "x": x, "y": y, "rotation": rotation, "cons": null}}

# UnitType.spawn(Team, float, float) (N2783,
# UnitType.java:611-613): rotation defaults to 0.
static func source_unit_type_spawn_xy_state(team: Variant, x: float, y: float) -> Dictionary:
	var result: Dictionary = source_unit_type_spawn_rotation_state(team, x, y, 0.0)
	result["chain"] = ["spawn_xy"] + result.get("chain", [])
	return result

# UnitType.spawn(float, float) (N2783,
# UnitType.java:615-617): team defaults to
# state.rules.defaultTeam (precomputed input).
static func source_unit_type_spawn_xy_default_state(default_team: Variant, x: float, y: float) -> Dictionary:
	var result: Dictionary = source_unit_type_spawn_xy_state(default_team, x, y)
	result["chain"] = ["spawn_xy_default"] + result.get("chain", [])
	return result

# UnitType.spawn(Team, Position) (N2783,
# UnitType.java:619-621): pos x/y read in GD.
static func source_unit_type_spawn_team_position_state(team: Variant, pos: Dictionary) -> Dictionary:
	var result: Dictionary = source_unit_type_spawn_xy_state(team, pos.get("x"), pos.get("y"))
	result["chain"] = ["spawn_team_position"] + result.get("chain", [])
	result["pos"] = pos
	return result

# UnitType.spawn(Position) (N2783,
# UnitType.java:623-625): team defaults to
# state.rules.defaultTeam (precomputed input).
static func source_unit_type_spawn_position_state(default_team: Variant, pos: Dictionary) -> Dictionary:
	var result: Dictionary = source_unit_type_spawn_team_position_state(default_team, pos)
	result["chain"] = ["spawn_position"] + result.get("chain", [])
	return result

# UnitType.spawn(Position, Team) (N2800,
# UnitType.java:627-629): delegates to
# spawn(Team, Position) with the arguments swapped.
# After spawn(Position) (623) and before hasWeapons
# (631) in Java order.
static func source_unit_type_spawn_position_team_state(pos: Dictionary, team: Variant) -> Dictionary:
	var result: Dictionary = source_unit_type_spawn_team_position_state(team, pos)
	result["chain"] = ["spawn_position_team"] + result.get("chain", [])
	result["pos"] = pos
	return result

static func has_weapons_state(weapons: Array) -> Dictionary:
	return {
		source_text.SOURCE_UNIT_TYPE_SOURCE_OWNER_KEY: source_runtime_owner_registry.PORT_GAME_SOURCE_UNIT_TYPE_HAS_WEAPONS_STATE,
		source_text.SOURCE_UNIT_TYPE_SOURCE_KEY: source_text.SOURCE_UNIT_TYPE_SOURCE,
		source_text.SOURCE_UNIT_TYPE_METHOD_KEY: source_text.SOURCE_UNIT_TYPE_HAS_WEAPONS_METHOD,
		source_text.SOURCE_UNIT_TYPE_CALL_KEY: source_text.SOURCE_UNIT_TYPE_HAS_WEAPONS_RETURN,
		source_text.SOURCE_UNIT_TYPE_WEAPONS_KEY: weapons,
		source_text.SOURCE_UNIT_TYPE_HAS_WEAPONS_KEY: not weapons.is_empty(),
	}

static func targetable_state(type_targetable: bool, vulnerable_with_payloads: bool, unit_is_payloadc: bool, unit_has_payload: bool, unit: Variant, targeter: Variant) -> Dictionary:
	var payload_targetable := vulnerable_with_payloads and unit_is_payloadc and unit_has_payload
	return {
		source_text.SOURCE_UNIT_TYPE_SOURCE_OWNER_KEY: source_runtime_owner_registry.PORT_GAME_SOURCE_UNIT_TYPE_TARGETABLE_STATE,
		source_text.SOURCE_UNIT_TYPE_SOURCE_KEY: source_text.SOURCE_UNIT_TYPE_SOURCE,
		source_text.SOURCE_UNIT_TYPE_METHOD_KEY: source_text.SOURCE_UNIT_TYPE_TARGETABLE_METHOD,
		source_text.SOURCE_UNIT_TYPE_CALL_KEY: source_text.SOURCE_UNIT_TYPE_TARGETABLE_RETURN,
		source_text.SOURCE_UNIT_TYPE_TARGETABLE_KEY: type_targetable or payload_targetable,
		source_text.SOURCE_UNIT_TYPE_PAYLOAD_TARGETABLE_KEY: payload_targetable,
		source_text.SOURCE_UNIT_TYPE_UNIT_KEY: unit,
		source_text.SOURCE_UNIT_TYPE_TARGETER_KEY: targeter,
	}

static func killable_state(type_killable: bool, unit: Variant) -> Dictionary:
	return {
		source_text.SOURCE_UNIT_TYPE_SOURCE_OWNER_KEY: source_runtime_owner_registry.PORT_GAME_SOURCE_UNIT_TYPE_KILLABLE_STATE,
		source_text.SOURCE_UNIT_TYPE_SOURCE_KEY: source_text.SOURCE_UNIT_TYPE_SOURCE,
		source_text.SOURCE_UNIT_TYPE_METHOD_KEY: source_text.SOURCE_UNIT_TYPE_KILLABLE_METHOD,
		source_text.SOURCE_UNIT_TYPE_CALL_KEY: source_text.SOURCE_UNIT_TYPE_KILLABLE_RETURN,
		source_text.SOURCE_UNIT_TYPE_KILLABLE_KEY: type_killable,
		source_text.SOURCE_UNIT_TYPE_UNIT_KEY: unit,
	}

static func hittable_state(type_hittable: bool, vulnerable_with_payloads: bool, unit_is_payloadc: bool, unit_has_payload: bool, unit: Variant) -> Dictionary:
	var payload_hittable := vulnerable_with_payloads and unit_is_payloadc and unit_has_payload
	return {
		source_text.SOURCE_UNIT_TYPE_SOURCE_OWNER_KEY: source_runtime_owner_registry.PORT_GAME_SOURCE_UNIT_TYPE_HITTABLE_STATE,
		source_text.SOURCE_UNIT_TYPE_SOURCE_KEY: source_text.SOURCE_UNIT_TYPE_SOURCE,
		source_text.SOURCE_UNIT_TYPE_METHOD_KEY: source_text.SOURCE_UNIT_TYPE_HITTABLE_METHOD,
		source_text.SOURCE_UNIT_TYPE_CALL_KEY: source_text.SOURCE_UNIT_TYPE_HITTABLE_RETURN,
		source_text.SOURCE_UNIT_TYPE_HITTABLE_KEY: type_hittable or payload_hittable,
		source_text.SOURCE_UNIT_TYPE_PAYLOAD_HITTABLE_KEY: payload_hittable,
		source_text.SOURCE_UNIT_TYPE_UNIT_KEY: unit,
	}

static func get_unit_stances_state(controller_is_command_ai: bool, command_is_mine: bool, mine_floor: bool, mine_walls: bool, present_ores: Array, stances: Array, extra_stances: Array, out: Array) -> Dictionary:
	var result_out: Array = out.duplicate(true)
	var returned_early := not controller_is_command_ai
	var branch := "none"
	if returned_early:
		return {
			"source_owner": source_runtime_owner_registry.PORT_GAME_SOURCE_UNIT_TYPE_GET_UNIT_STANCES_STATE,
			"source": source_text.SOURCE_UNIT_TYPE_SOURCE,
			"method": source_text.SOURCE_UNIT_TYPE_GET_UNIT_STANCES_METHOD,
			"command_guard": source_text.SOURCE_UNIT_TYPE_GET_UNIT_STANCES_COMMAND_GUARD,
			"controller_is_command_ai": controller_is_command_ai,
			"out": result_out,
			"returned_early": true,
			"branch": branch,
		}
	branch = "mine" if command_is_mine else "compatible"
	if command_is_mine:
		result_out.append("UnitStance.mineAuto")
		for ore_variant in present_ores:
			var ore: Dictionary = ore_variant if ore_variant is Dictionary else {}
			var ore_available := bool(ore.get("can_mine", false)) and ((mine_floor and bool(ore.get("has_ore", false))) or (mine_walls and bool(ore.get("has_wall_ore", false))))
			if ore_available and ore.get("item_stance", null) != null:
				result_out.append(ore.get("item_stance"))
	else:
		for stance_variant in stances:
			var stance: Dictionary = stance_variant if stance_variant is Dictionary else {}
			if bool(stance.get("compatible", false)):
				result_out.append(stance.get("stance"))
	result_out.append_array(extra_stances)
	return {
		"source_owner": source_runtime_owner_registry.PORT_GAME_SOURCE_UNIT_TYPE_GET_UNIT_STANCES_STATE,
		"source": source_text.SOURCE_UNIT_TYPE_SOURCE,
		"method": source_text.SOURCE_UNIT_TYPE_GET_UNIT_STANCES_METHOD,
		"command_guard": source_text.SOURCE_UNIT_TYPE_GET_UNIT_STANCES_COMMAND_GUARD,
		"mine_command_guard": source_text.SOURCE_UNIT_TYPE_GET_UNIT_STANCES_MINE_COMMAND_GUARD,
		"mine_auto": source_text.SOURCE_UNIT_TYPE_GET_UNIT_STANCES_MINE_AUTO,
		"extra_stances_call": source_text.SOURCE_UNIT_TYPE_GET_UNIT_STANCES_EXTRA,
		"controller_is_command_ai": controller_is_command_ai,
		"command_is_mine": command_is_mine,
		"mine_floor": mine_floor,
		"mine_walls": mine_walls,
		"present_ores": present_ores,
		"stances": stances,
		"extra_stances": extra_stances,
		"out": result_out,
		"returned_early": returned_early,
		"branch": branch,
	}

static func allow_stance_state(stance: Variant, controller_is_command_ai: bool, command_is_mine: bool, mine_floor: bool, mine_walls: bool, present_ores: Array, stances: Array, extra_stances: Array, out: Array) -> Dictionary:
	var stopped: bool = stance == "UnitStance.stop"
	if stopped:
		return {
			"source_owner": source_runtime_owner_registry.PORT_GAME_SOURCE_UNIT_TYPE_ALLOW_STANCE_STATE,
			"source": source_text.SOURCE_UNIT_TYPE_SOURCE,
			"method": source_text.SOURCE_UNIT_TYPE_ALLOW_STANCE_METHOD,
			"stop_guard": source_text.SOURCE_UNIT_TYPE_ALLOW_STANCE_STOP_GUARD,
			"stance": stance,
			"stopped": true,
			"allowed": true,
		}
	var stances_state := get_unit_stances_state(controller_is_command_ai, command_is_mine, mine_floor, mine_walls, present_ores, stances, extra_stances, out)
	var allowed: bool = stances_state.get("out", []).has(stance)
	return {
		"source_owner": source_runtime_owner_registry.PORT_GAME_SOURCE_UNIT_TYPE_ALLOW_STANCE_STATE,
		"source": source_text.SOURCE_UNIT_TYPE_SOURCE,
		"method": source_text.SOURCE_UNIT_TYPE_ALLOW_STANCE_METHOD,
		"stop_guard": source_text.SOURCE_UNIT_TYPE_ALLOW_STANCE_STOP_GUARD,
		"return_expr": source_text.SOURCE_UNIT_TYPE_ALLOW_STANCE_RETURN,
		"stance": stance,
		"stopped": false,
		"allowed": allowed,
		"stances_state": stances_state,
	}

static func allow_command_state(commands: Array, command: Variant) -> Dictionary:
	return {
		"source_owner": source_runtime_owner_registry.PORT_GAME_SOURCE_UNIT_TYPE_ALLOW_COMMAND_STATE,
		"source": source_text.SOURCE_UNIT_TYPE_SOURCE,
		"method": source_text.SOURCE_UNIT_TYPE_ALLOW_COMMAND_METHOD,
		"return_expr": source_text.SOURCE_UNIT_TYPE_ALLOW_COMMAND_RETURN,
		"commands": commands,
		"command": command,
		"allowed": commands.has(command),
	}

static func update_state(unit: Variant) -> Dictionary:
	return {"source_owner": source_runtime_owner_registry.PORT_GAME_SOURCE_UNIT_TYPE_UPDATE_STATE, "source": source_text.SOURCE_UNIT_TYPE_SOURCE, "method": source_text.SOURCE_UNIT_TYPE_UPDATE_METHOD, "no_op": true, "unit": unit, "body": source_text.SOURCE_UNIT_TYPE_NO_OP_BODY}

static func update_payload_state(unit: Variant, unit_holder: Variant, building_holder: Variant) -> Dictionary:
	return {"source_owner": source_runtime_owner_registry.PORT_GAME_SOURCE_UNIT_TYPE_UPDATE_PAYLOAD_STATE, "source": source_text.SOURCE_UNIT_TYPE_SOURCE, "method": source_text.SOURCE_UNIT_TYPE_UPDATE_PAYLOAD_METHOD, "no_op": true, "unit": unit, "unit_holder": unit_holder, "building_holder": building_holder, "body": source_text.SOURCE_UNIT_TYPE_NO_OP_BODY}

static func killed_state(unit: Variant) -> Dictionary:
	return {"source_owner": source_runtime_owner_registry.PORT_GAME_SOURCE_UNIT_TYPE_KILLED_STATE, "source": source_text.SOURCE_UNIT_TYPE_SOURCE, "method": source_text.SOURCE_UNIT_TYPE_KILLED_METHOD, "no_op": true, "unit": unit, "body": source_text.SOURCE_UNIT_TYPE_NO_OP_BODY}

static func landed_state(unit: Variant) -> Dictionary:
	return {"source_owner": source_runtime_owner_registry.PORT_GAME_SOURCE_UNIT_TYPE_LANDED_STATE, "source": source_text.SOURCE_UNIT_TYPE_SOURCE, "method": source_text.SOURCE_UNIT_TYPE_LANDED_METHOD, "no_op": true, "unit": unit, "body": source_text.SOURCE_UNIT_TYPE_NO_OP_BODY}

static func source_unit_type_estimate_dps_state(cached_dps: float, weapons_dps_sum: float, has_kill_shooter_weapon: bool) -> Dictionary:
	# UnitType.estimateDps() (UnitType.java:1132-1144,
	# `public float estimateDps(){` /
	# `if(dpsEstimate < 0){` /
	# `dpsEstimate = weapons.sumf(Weapon::dps);` /
	# `if(weapons.contains(w -> w.bullet.killShooter)){` /
	# `dpsEstimate /= 15f;` /
	# `return dpsEstimate;`).
	# The cache check is `dpsEstimate < 0` (NOT `>= 0f`):
	# a cached value of 0.0 IS a hit (0 is not < 0), and a
	# negative cache (-1, the `dpsEstimate = -1,` init,
	# UnitType.java:104) recomputes. The suicide leg divides
	# the SAME field that was just summed (`dpsEstimate /=
	# 15f;`), so the divided value is what gets cached -- the
	# pure function returns the divided value through both
	# `estimate_dps` and `cached_dps` on the
	# "computed_suicide" branch. `cached_dps` is the runtime
	# cache (`dpsEstimate = -1,`, UnitType.java:104 -- -1
	# means "not computed yet"; the field doc says "a VERY
	# ROUGH estimate of unit DPS; initialized in init()").
	# `weapons_dps_sum` is the caller-summed
	# `weapons.sumf(Weapon::dps)` (UnitType.java:1136):
	# Weapon.dps() (Weapon.java:188-190, `(bullet.
	# estimateDPS() / reload) * shoot.shots * 60f`) is NOT
	# ported yet, so the sum arrives as a float param (the
	# N2529 precedent -- the spawn unit DPS was a param until
	# this slice). `has_kill_shooter_weapon` is the
	# caller-side `weapons.contains(w -> w.bullet.
	# killShooter)` guard (UnitType.java:1139): the caller
	# scans the weapons for a bullet with `killShooter`
	# (BulletType.java:105); the function cannot scan weapons
	# from a float param.
	# LIVE CONSEQUENCE: DORMANT live today.
	# estimateDps() is a read/estimate, not per-tick, and no
	# caller reads the new function today (the N2529 bullet
	# function still takes `spawn_unit_dps` /
	# `despawn_unit_dps` as float params; wiring N2529 ->
	# N2533 is a separate consumer slice; C11 HUD / stats
	# display reads `estimate_dps` in a later slice) -> live
	# behavior does NOT change. `estimateDps()` is also called
	# from `UnitType.init()` (UnitType.java:1129) -- that is a
	# content-init call site, not a per-tick driver, and this
	# slice does not wire init().
	# No gameplay change: one pure function + register +
	# test + proof only. NO driver tick call site.
	if cached_dps >= 0.0:
		return {"estimate_dps": cached_dps, "cached_dps": cached_dps, "branch": "cached"}
	var dps: float = weapons_dps_sum
	if has_kill_shooter_weapon:
		dps /= 15.0
		return {"estimate_dps": dps, "cached_dps": dps, "branch": "computed_suicide"}
	return {"estimate_dps": dps, "cached_dps": dps, "branch": "computed"}

static func source_unit_type_weapons_dps_sum_state(weapons_dps: Array) -> Dictionary:
	# The sum leg of UnitType.estimateDps() (UnitType.java:1136,
	# `public float estimateDps(){` /
	# `dpsEstimate = weapons.sumf(Weapon::dps);` /
	# `return dpsEstimate;`).
	# `weapons` is `public Seq<Weapon> weapons = new Seq<>();`
	# (UnitType.java:288). `weapons_dps` is the caller-computed
	# per-weapon dps Array, one float per weapon, each value
	# from `source_weapon_dps_state` (N2534, Weapon.dps(),
	# Weapon.java:188-190, `(bullet.estimateDPS() / reload) *
	# shoot.shots * 60f`): this function does NOT call
	# Weapon.dps() directly -- calling it here would force all
	# 13 bullet params into the UnitType signature (the
	# N2528/N2529/N2533 param-driven precedent). The total
	# starts at 0.0, so an empty weapons Seq sums to 0.0 (arc
	# Seq.sumf starts from 0). The single return key is
	# `weapons_dps_sum` (the N2526 precedent -- every return
	# key is a symbol).
	# LIVE CONSEQUENCE: DORMANT live today.
	# The sum is a read/estimate, not per-tick, and no caller
	# reads the new function today (N2533 still takes
	# `weapons_dps_sum` as a float param; the consumer that
	# calls this sum and passes it into
	# `source_unit_type_estimate_dps_state` is a later slice;
	# C11 HUD / stats display reads `weapons_dps_sum` in a
	# later slice) -> live behavior does NOT change.
	# No gameplay change: one pure function + register +
	# test + proof only. NO driver tick call site.
	var total: float = 0.0
	for value in weapons_dps:
		total += float(value)
	return {"weapons_dps_sum": total}

# UnitType.createIcons(MultiPacker) (N2800,
# UnitType.java:1222-1298): super first, then the
# null-constructor throw with its exact message;
# atlas regions without an existing outline get one
# packed; the outlines block walks outlineSeq plus
# the optional leg base, crawler segment outlines
# and the weapon filter; tank treads crop a 1-wide
# slice and roll frames with pull offset and mod.
# After estimateDps (1132) and before getBuildTime
# (1317) in Java order.
static func source_unit_type_create_icons_state(type_desc: Dictionary, packer: Variant, sample: Variant, to_outline: Array, outline_targets: Array, leg_base_target: Variant, weapons: Array, tread_pixels: Array) -> Dictionary:
	var ops: Array = [{"op": "super_create_icons", "packer": packer}]
	var outline_color: Variant = type_desc.get("outline_color")
	var outline_radius: Variant = type_desc.get("outline_radius")
	if not type_desc.get("constructor_present"):
		var message: String = "No constructor set up for unit '" + str(type_desc.get("name")) + "', add this argument to your units field: `constructor = UnitEntity::create`"
		return {"ops": ops, "throws": true, "message": message, "sample": null, "tread_frames": []}
	ops.append({"op": "constructor_get"})
	ops.append({"op": "get_regions_to_outline"})
	for region in to_outline:
		if region.get("is_atlas") and not region.get("outline_exists"):
			var region_name: String = str(region.get("name"))
			ops.append({"op": "packer_get", "name": region_name})
			ops.append({"op": "pixmaps_outline", "name": region_name, "outline_color": outline_color, "outline_radius": outline_radius})
			ops.append({"op": "check_bleed", "name": region_name})
			ops.append({"op": "packer_add", "page": "main", "name": region_name + "-outline"})
			ops.append({"op": "dispose", "name": region_name})
	if type_desc.get("outlines"):
		var targets: Array = outline_targets.duplicate()
		if type_desc.get("leg_base_exists"):
			targets.append(leg_base_target)
		for target in targets:
			if not target.get("found"):
				continue
			var always: bool = bool(type_desc.get("always_create_outline")) and bool(target.get("is_region"))
			ops.append({"op": "make_outline", "page": "main", "target": target.get("name"), "always": always, "outline_color": outline_color, "outline_radius": outline_radius})
		if type_desc.get("sample_is_crawlc"):
			var segment_names: Array = type_desc.get("segment_region_names", [])
			for i in range(int(type_desc.get("segments", 0))):
				ops.append({"op": "make_outline_segment", "region": segment_names[i], "name": str(type_desc.get("name")) + "-segment-outline" + str(i), "outline_color": outline_color, "outline_radius": outline_radius})
		for weapon in weapons:
			var weapon_name: String = str(weapon.get("name"))
			var mod_name: Variant = type_desc.get("mod_name")
			if weapon_name != "" and (mod_name == null or weapon_name.begins_with(str(mod_name))) and (weapon.get("top") or not weapon.get("outlined") or weapon.get("parts_under")):
				var weapon_always: bool = not weapon.get("top") or bool(weapon.get("parts_under"))
				ops.append({"op": "make_outline", "page": "main", "target": weapon.get("region_name"), "always": weapon_always, "outline_color": outline_color, "outline_radius": outline_radius})
	var tread_frames: Array = []
	if type_desc.get("sample_is_tankc"):
		ops.append({"op": "packer_get_tread"})
		var rects: Array = type_desc.get("tread_rects", [])
		for r in range(rects.size()):
			var rect: Dictionary = rects[r]
			var crop_x: int = int(float(rect.get("x")) + float(type_desc.get("tread_width")) / 2.0)
			var crop_y: int = int(float(rect.get("y")) + float(type_desc.get("tread_height")) / 2.0)
			var slice_height: int = int(float(rect.get("height")))
			var slice: Array = []
			for yy in range(slice_height):
				slice.append(tread_pixels[crop_y + yy][crop_x])
			for i in range(int(type_desc.get("tread_frames", 0))):
				var pull_offset: int = int(type_desc.get("tread_pull_offset", 0))
				var frame: Array = []
				for yy in range(slice_height):
					var idx: int = yy + i
					if idx >= slice_height:
						idx -= slice_height
						idx += pull_offset
						idx = ((idx % slice_height) + slice_height) % slice_height
					frame.append(slice[idx])
				tread_frames.append(frame)
				ops.append({"op": "packer_add", "page": "main", "name": str(type_desc.get("name")) + "-treads" + str(r) + "-" + str(i), "frame": frame})
				ops.append({"op": "dispose_frame", "name": str(type_desc.get("name")) + "-treads" + str(r) + "-" + str(i)})
			ops.append({"op": "dispose_slice", "rect": r})
	return {"ops": ops, "throws": false, "message": null, "sample": sample, "tread_frames": tread_frames}

# UnitType.postInit() (N2687, UnitType.java:536-548):
# an unset database tag becomes the air, naval or
# ground unit tag, then super.postInit() runs. The
# frame carries the tag (null when unset), the
# flying/naval flags and the super frame; GD calls
# the ported UnlockableContent.postInit of this same
# slice for the super leg. Third of the six N2687
# bundled methods, before afterPatch (1301).
# TRAP (flag order): flying is checked before naval.
# Draft correction: the draft listed last stmt 539;
# the pinned body ends at 548 with the super call.
static func source_unit_type_post_init_state(database_tag: Variant, flying: bool, naval: bool, database_category: Variant, content_type_name: String, shown_planets: Array, database_tabs: Array) -> Dictionary:
	var tag: Variant = database_tag
	if tag == null or tag == "":
		if flying:
			tag = "unit-air"
		elif naval:
			tag = "unit-naval"
		else:
			tag = "unit-ground"
	return source_content_registry_runtime_state.source_unlockable_content_post_init_state(database_category, tag, content_type_name, shown_planets, database_tabs)

# UnitType.afterPatch() (N2687, UnitType.java:
# 1301-1310) with the private initPathType helper
# (889-909): super resets stats, the requirement
# memos null, and the path type recomputes from the
# naval/allowLegStep/flying/hovering flags. GD calls
# the ported UnlockableContent.afterPatch of this
# same slice for the super leg. Fifth of the six
# N2687 bundled methods, before beforeParse (1312).
# TRAP (no flying cost): the pathCost ternary has
# no flying branch -- a flying unit gets the ground
# path cost with the none flowfield. Naval beats
# allowLegStep in both ternaries.
static func source_unit_type_after_patch_state(stats_intialized: bool, naval: bool, allow_leg_step: bool, flying: bool, hovering: bool) -> Dictionary:
	var super_state: Dictionary = source_content_registry_runtime_state.source_unlockable_content_after_patch_state(stats_intialized)
	var flowfield_path_type: int = 2 if naval else 1 if allow_leg_step else 4 if flying else 5 if hovering else 0
	var path_cost: String = "ControlPathfinder.costNaval" if naval else "ControlPathfinder.costLegs" if allow_leg_step else "ControlPathfinder.costHover" if hovering else "ControlPathfinder.costGround"
	var path_cost_id: int = 3 if naval else 2 if allow_leg_step else 1 if hovering else 0
	return {"stats_intialized": super_state.get("stats_intialized"), "stats": super_state.get("stats"), "total_requirements": null, "cached_requirements": null, "first_requirements": null, "flowfield_path_type": flowfield_path_type, "path_cost": path_cost, "path_cost_id": path_cost_id}

# UnitType.beforeParse() (N2687, UnitType.java:
# 1312-1314): nulls the three requirement memos
# before parsing. Fourth of the six N2687 bundled
# methods, after afterPatch (1301) in Java order,
# before getBuildTime (1317).
# TRAP (chained): all three null even when some
# are already null.
static func source_unit_type_before_parse_state(total_requirements: Variant, cached_requirements: Variant, first_requirements: Variant) -> Dictionary:
	return {"total_requirements": null, "cached_requirements": null, "first_requirements": null}

# UnitType.getBuildTime() (N2661, UnitType.java:1317-1320):
#     public float getBuildTime(){
#         getTotalRequirements();
#         return buildTime;
#     }
# Frame: the frame supplies the accumulated buildTime
# precomputed -- the getTotalRequirements() call and its
# totalRequirements memo live in C8-30 SLOT-C1, not here.
# GD returns the precomputed value in the envelope. First
# of the three UnitType methods in this slice
# (UnitType.java:1317), after weapons_dps_sum
# (UnitType.java:1136) in Java order.
# LIVE CONSEQUENCE: DORMANT live today.
# getBuildTime() is a read, not per-tick, and no caller
# reads the new function today (the C1 requirements chain
# is not ported yet; C11 stats display reads `build_time`
# in a later slice) -> live behavior does NOT change.
# No gameplay change: one pure function + register +
# test + proof only. NO driver tick call site.
static func source_unit_type_get_build_time_state(build_time: float) -> Dictionary:
	return {"build_time": build_time}

# UnitType requirements-chain accumulation helper (N2662):
# adds one {"item", "amount"} stack, scaled, into the
# merged Dictionary + first-seen order Array (the N2658
# ItemSeq-accumulation precedent: a Dictionary, item name
# -> total amount, not a live ItemSeq object). Java
# ItemSeq.add(Item, int) sums into values[item.id]
# (ItemSeq.java:126-131); GD merges by item name.
static func _unit_type_add_stack_amounts(merged: Dictionary, order: Array, stack: Dictionary, scale: int) -> void:
	var item_name: String = str(stack.get("item", ""))
	var amount: int = int(stack.get("amount", 0)) * scale
	if not merged.has(item_name):
		merged[item_name] = 0
		order.append(item_name)
	merged[item_name] = int(merged[item_name]) + amount

# UnitType.getTotalRequirements() (N2662, UnitType.java:1323-1347):
#     public ItemStack[] getTotalRequirements(){
#         if(totalRequirements == null){
#             UnitType[] ret = {null};
#             float[] timeret = {0f};
#             ItemStack[] result = getRequirements(ret, timeret);
#             //prevents stack overflow if requirements are circular and result != null
#             totalRequirements = ItemStack.empty;
#             if(result != null){
#                 ItemSeq total = new ItemSeq();
#                 total.add(result);
#                 if(ret[0] != null){
#                     total.add(ret[0].getTotalRequirements());
#                 }
#                 totalRequirements = total.toArray();
#             }
#             for(var stack : totalRequirements){
#                 buildTime += stack.item.cost * stack.amount;
#             }
#         }
#         return totalRequirements;
#     }
# Frame: the frame supplies the totalRequirements memo (null
# when not yet computed), the current buildTime field, the
# precomputed getRequirements(ret, timeret) result (an Array
# of {"item", "amount"} dicts, or null), the prev unit ret[0]
# (a unit-type name string, or null), that prev unit's
# precomputed getTotalRequirements() result, and the item->cost
# table (Item.cost, Item.java:35, default 1f). GD does the
# ItemSeq accumulation and the buildTime sum itself. The
# timeret out-param is computed by getRequirements but never
# read here, so it is not a param. The memo travels in and
# out (the estimateDps cached_dps precedent). First of the
# two UnitType methods in this slice (UnitType.java:1323),
# after getBuildTime (UnitType.java:1317) in Java order.
# TRAP (empty result is not null): when the getRequirements
# result is null, Java sets the memo to ItemStack.empty and
# the loop adds nothing -- GD returns an empty Array and the
# incoming buildTime unchanged, NOT null.
# TRAP (zero totals are skipped): ItemSeq.toArray()
# (ItemSeq.java:58-71) only emits values[i] != 0, so an item
# whose merged amount is exactly 0 produces no stack at all
# -- the proof pins the skipped slot.
# TRAP (order): Java ItemSeq.toArray() emits in
# Vars.content.item(id) order; the GD frame carries no id
# table, so the envelope preserves first-seen (add) order --
# result stacks first, then prev-unit stacks.
# LIVE CONSEQUENCE: DORMANT live today.
# getTotalRequirements() is a read, not per-tick, and no
# caller reads the new function today (N2661's getBuildTime
# takes build_time as a precomputed float param; the consumer
# that calls this function and passes its build_time into
# source_unit_type_get_build_time_state is a later slice; C11
# stats display reads `requirements` in a later slice) ->
# live behavior does NOT change. No gameplay change: one pure
# function + register + test + proof only. NO driver tick
# call site.
static func source_unit_type_get_total_requirements_state(total_requirements: Variant, build_time: float, requirements_result: Variant, prev_unit: Variant, prev_total_requirements: Variant, item_costs: Dictionary) -> Dictionary:
	if total_requirements != null:
		return {"requirements": total_requirements, "total_requirements": total_requirements, "build_time": build_time, "branch": "cached"}
	if requirements_result == null:
		return {"requirements": [], "total_requirements": [], "build_time": build_time, "branch": "empty"}
	var merged: Dictionary = {}
	var order: Array = []
	for stack_variant in requirements_result:
		var stack: Dictionary = stack_variant if stack_variant is Dictionary else {}
		_unit_type_add_stack_amounts(merged, order, stack, 1)
	if prev_unit != null:
		var prev_stacks: Array = prev_total_requirements if prev_total_requirements is Array else []
		for stack_variant in prev_stacks:
			var stack: Dictionary = stack_variant if stack_variant is Dictionary else {}
			_unit_type_add_stack_amounts(merged, order, stack, 1)
	var requirements: Array = []
	var computed_build_time: float = build_time
	for item_name in order:
		var amount: int = int(merged[item_name])
		if amount != 0:
			requirements.append({"item": item_name, "amount": amount})
			computed_build_time += float(amount) * float(item_costs.get(item_name, 0.0))
	return {"requirements": requirements, "total_requirements": requirements, "build_time": computed_build_time, "branch": "computed"}

# UnitType.getRequirements(UnitType[], float[]) (N2662, UnitType.java:1350-1398):
#     public @Nullable ItemStack[] getRequirements(@Nullable UnitType[] prevReturn, @Nullable float[] timeReturn){
#         //find reconstructor
#         var rec = (Reconstructor)content.blocks().find(b -> b instanceof Reconstructor re && re.upgrades.contains(u -> u[1] == this));
#         if(rec != null && rec.findConsumer(i -> i instanceof ConsumeItems) instanceof ConsumeItems ci){
#             if(prevReturn != null){
#                 prevReturn[0] = rec.upgrades.find(u -> u[1] == this)[0];
#             }
#             if(timeReturn != null){
#                 timeReturn[0] = rec.constructTime;
#             }
#             return ci.items;
#         }else{
#             //find a factory
#             var factory = (UnitFactory)content.blocks().find(u -> u instanceof UnitFactory uf && uf.plans.contains(p -> p.unit == this));
#             if(factory != null){
#                 var plan = factory.plans.find(p -> p.unit == this);
#                 if(timeReturn != null){
#                     timeReturn[0] = plan.time;
#                 }
#                 return plan.requirements;
#             }else{
#                 //find an assembler
#                 var assembler = (UnitAssembler)content.blocks().find(u -> u instanceof UnitAssembler a && a.plans.contains(p -> p.unit == this));
#                 if(assembler != null){
#                     var plan = assembler.plans.find(p -> p.unit == this);
#                     if(timeReturn != null){
#                         timeReturn[0] = plan.time;
#                     }
#                     ItemSeq reqs = new ItemSeq();
#                     for(var bstack : plan.requirements){
#                         if(bstack.item instanceof Block block){
#                             for(var stack : block.requirements){
#                                 reqs.add(stack.item, stack.amount * bstack.amount);
#                             }
#                         }else if(bstack.item instanceof UnitType unit){
#                             for(var stack : unit.getTotalRequirements()){
#                                 reqs.add(stack.item, stack.amount * bstack.amount);
#                             }
#                         }
#                     }
#                     return reqs.toArray();
#                 }
#             }
#         }
#         return null;
#     }
# Frame: the frame supplies the precomputed block lookup --
# lookup_kind ("reconstructor" / "factory" / "assembler" /
# "none") and its data: the reconstructor prev unit +
# constructTime + ConsumeItems items, or the factory/assembler
# plan time + plan requirements. The content.blocks() search
# itself is NOT ported here. Assembler plan entries are
# PayloadStacks (PayloadStack.java:8, item is
# UnlockableContent): each entry carries {"item", "amount",
# "kind", "requirements"} where "requirements" is the
# precomputed expansion -- block.requirements
# (Block.java:356) for a Block entry, the unit's precomputed
# getTotalRequirements() for a UnitType entry. An entry whose
# item is neither a Block nor a UnitType is skipped, exactly
# as Java falls through both instanceof checks. Second of the
# two UnitType methods in this slice (UnitType.java:1350),
# after getTotalRequirements in Java order, before
# getFirstRequirements (UnitType.java:1400).
# TRAP (factory returns the plan as-is): the factory leg
# returns plan.requirements directly, with no ItemSeq pass --
# GD strips only the assembler frame scaffolding ("kind" /
# "requirements") and keeps every stack, including any
# zero-amount stack. Only the assembler leg accumulates (and
# skips zero totals, the ItemSeq.toArray rule).
# TRAP (none leaves the out-params untouched): when no block
# matches, Java returns null without writing prevReturn or
# timeReturn -- GD returns prev_unit null and time 0.0, the
# values the caller initializes (getTotalRequirements uses
# ret = {null} and timeret = {0f}).
# LIVE CONSEQUENCE: DORMANT live today.
# getRequirements() is a read, not per-tick, and no caller
# reads the new function today (N2661's getFirstRequirements
# and researchRequirements take the getRequirements result
# as a precomputed param; the consumer that calls this
# function is a later slice) -> live behavior does NOT
# change. No gameplay change: one pure function + register
# + test + proof only. NO driver tick call site.
static func source_unit_type_get_requirements_state(lookup_kind: String, prev_unit: Variant, construct_time: float, consumer_items: Variant, plan_time: float, plan_requirements: Array) -> Dictionary:
	if lookup_kind == "reconstructor":
		return {"requirements": consumer_items, "prev_unit": prev_unit, "time": construct_time, "branch": "reconstructor"}
	if lookup_kind == "factory":
		var factory_requirements: Array = []
		for stack_variant in plan_requirements:
			var entry: Dictionary = stack_variant if stack_variant is Dictionary else {}
			factory_requirements.append({"item": entry.get("item"), "amount": entry.get("amount", 0)})
		return {"requirements": factory_requirements, "prev_unit": null, "time": plan_time, "branch": "factory"}
	if lookup_kind == "assembler":
		var merged: Dictionary = {}
		var order: Array = []
		for entry_variant in plan_requirements:
			var entry: Dictionary = entry_variant if entry_variant is Dictionary else {}
			var entry_amount: int = int(entry.get("amount", 0))
			var kind: String = str(entry.get("kind", ""))
			if kind != "block" and kind != "unit":
				continue
			var expansions: Array = entry.get("requirements", [])
			for stack_variant in expansions:
				var stack: Dictionary = stack_variant if stack_variant is Dictionary else {}
				_unit_type_add_stack_amounts(merged, order, stack, entry_amount)
		var requirements: Array = []
		for item_name in order:
			var amount: int = int(merged[item_name])
			if amount != 0:
				requirements.append({"item": item_name, "amount": amount})
		return {"requirements": requirements, "prev_unit": null, "time": plan_time, "branch": "assembler"}
	return {"requirements": null, "prev_unit": null, "time": 0.0, "branch": "none"}

# UnitType.getFirstRequirements() (N2661, UnitType.java:1400-1405):
#     public @Nullable ItemStack[] getFirstRequirements(){
#         if(firstRequirements == null){
#             firstRequirements = getRequirements(null, null);
#         }
#         return firstRequirements;
#     }
# Frame: the frame supplies the memoized firstRequirements
# (null when not yet computed) plus the precomputed
# getRequirements(null, null) result (an Array of {"item",
# "amount"} dicts, or null). GD returns both the returned
# array and the updated memo in the envelope (the
# estimateDps cached_dps precedent). getRequirements itself
# lives in C8-30 SLOT-C1, not here. The result is
# @Nullable: a null computed result stays null. Second of
# the three UnitType methods (UnitType.java:1400), after
# getBuildTime in Java order.
# LIVE CONSEQUENCE: DORMANT live today.
# getFirstRequirements() is a read, not per-tick, and no
# caller reads the new function today (the C1 requirements
# chain is not ported yet) -> live behavior does NOT change.
# No gameplay change: one pure function + register +
# test + proof only. NO driver tick call site.
static func source_unit_type_get_first_requirements_state(first_requirements: Variant, requirements: Variant) -> Dictionary:
	if first_requirements != null:
		return {"requirements": first_requirements, "first_requirements": first_requirements}
	return {"requirements": requirements, "first_requirements": requirements}

# UnitType.checkEntityMapping(Unit) (N2802,
# UnitType.java:853-887): constructor presence,
# name-map backfill and the class-id sanity check.
# Frame: entity descriptor; EntityMapping.map
# results arrive precomputed (name_mapped,
# class_mapped, mapped_class_id) and the throw
# legs return the exact IllegalArgumentException
# message instead of raising. TRAP (put before
# throw): the name-map backfill happens BEFORE
# the sanity check, so a throwing call can still
# have registered the name. TRAP (short-circuit):
# an unmapped class id throws without consulting
# the mapped constructor class id
# UnitType.supportsEnv(int) (N2884,
# UnitType.java:754-756): twin-register via original
# owner N1631 (approved 2026-12-22); three bitmask
# legs short-circuit in Java order, env=0 is false,
# envRequired=0 passes the required leg.
static func source_unit_type_supports_env_state(env_enabled: int, env_disabled: int, env_required: int, env: int) -> Dictionary:
	var checks: Array = ["enabled"]
	if (env_enabled & env) == 0:
		return {"supports_env": false, "checks": checks}
	checks.append("disabled")
	if (env_disabled & env) != 0:
		return {"supports_env": false, "checks": checks}
	checks.append("required")
	return {"supports_env": env_required == 0 or (env_required & env) == env_required, "checks": checks}

# UnitType.isBanned() (N2884, UnitType.java:759-761):
# twin-register via original owner N1630 (approved
# 2026-12-22); pure delegate to the precomputed
# state.rules.isBanned(this) callee result.
static func source_unit_type_is_banned_state(banned: bool, self_unit: Variant) -> Dictionary:
	return {"is_banned": banned, "ops": [["is_banned", self_unit]]}

# UnitType.getDependencies(Cons<UnlockableContent>)
# (N2871, UnitType.java:764-780): twin-register via
# original owner N1316 (approved 2026-12-21);
# descriptor blocks in content order, only
# Reconstructor recipes whose result slot recipe[1]
# is this unit cons.get the block (duplicates kept),
# then every research requirement item. A short
# recipe or null stack errors with the executed
# prefix kept.
static func source_unit_type_get_dependencies_state(blocks: Array, research_requirements: Array, self_unit: Variant) -> Dictionary:
	var dependencies: Array = []
	var ops: Array = []
	for entry in blocks:
		if not bool(entry.get("is_reconstructor", false)):
			continue
		for recipe in entry.get("upgrades", []):
			if not (recipe is Array) or recipe.size() < 2:
				return {"dependencies": dependencies, "ops": ops, "error": "ArrayIndexOutOfBoundsException: Index 1 out of bounds"}
			if recipe[1] == self_unit:
				dependencies.append(entry.get("block"))
				ops.append(["cons_get", entry.get("block")])
	for stack in research_requirements:
		if stack == null:
			return {"dependencies": dependencies, "ops": ops, "error": "NullPointerException: Cannot read field item because stack is null"}
		dependencies.append(stack.get("item"))
		ops.append(["cons_get", stack.get("item")])
	return {"dependencies": dependencies, "ops": ops, "error": null}

# (mapped_id_checked stays false).
static func source_unit_type_check_entity_mapping_state(name: String, constructor_present: bool, name_mapped: bool, class_id: int, class_mapped: bool, mapped_class_id: int, example_class_name: String) -> Dictionary:
	var ops: Array = []
	if not constructor_present:
		var msg: String = "No constructor set up for unit '" + name + "': Assign `constructor = [your unit constructor]`. Vanilla defaults are:\n  \"flying\": UnitEntity::create\n  \"mech\": MechUnit::create\n  \"legs\": LegsUnit::create\n  \"naval\": UnitWaterMove::create\n  \"payload\": PayloadUnit::create\n  \"missile\": TimedKillUnit::create\n  \"tank\": TankUnit::create\n  \"hover\": ElevationMoveUnit::create\n  \"tether\": BuildingTetherPayloadUnit::create\n  \"crawl\": CrawlUnit::create\n"
		return {"ops": ops, "name_map_put": false, "mapped_id_checked": false, "throws": msg}
	var name_map_put: bool = false
	if not name_mapped:
		ops.append({"op": "name_map_put", "name": name})
		name_map_put = true
	var mapped_id_checked: bool = false
	var invalid: bool = false
	if not class_mapped:
		invalid = true
	else:
		mapped_id_checked = true
		invalid = class_id != mapped_class_id
	if invalid:
		var msg2: String = "Invalid class ID for `" + example_class_name + "` detected (found: " + str(class_id) + "). Potential fixes:\n- Register with `EntityMapping.register(\"some-unique-name\", " + example_class_name + "::new)` to get an ID, and store it somewhere.\n- Override `" + example_class_name + "#classId()` to return that ID.\n"
		return {"ops": ops, "name_map_put": name_map_put, "mapped_id_checked": mapped_id_checked, "throws": msg2}
	return {"ops": ops, "name_map_put": name_map_put, "mapped_id_checked": mapped_id_checked, "throws": null}

# UnitType.researchRequirements() (N2661, UnitType.java:1408-1430):
#     @Override
#     public ItemStack[] researchRequirements(){
#         if(cachedRequirements != null){
#             return cachedRequirements;
#         }
#         ItemStack[] stacks = getRequirements(null, null);
#         if(stacks != null){
#             ItemStack[] out = new ItemStack[stacks.length];
#             for(int i = 0; i < out.length; i++){
#                 out[i] = new ItemStack(stacks[i].item, UI.roundAmount((int)(stacks[i].amount * researchCostMultiplier)));
#             }
#             //remove zero-requirements for automatic unlocks
#             out = Structs.filter(ItemStack.class, out, stack -> stack.amount > 0);
#             cachedRequirements = out;
#             return out;
#         }
#         return super.researchRequirements();
#     }
# Frame: the frame supplies the memoized cachedRequirements
# (null when not yet computed), the precomputed
# getRequirements(null, null) stacks (an Array of {"item",
# "amount"} dicts, or null), the researchCostMultiplier field
# (UnitType.java:112, default 50) and the precomputed super
# result for the fallback leg. GD returns the requirements
# plus the updated memo plus the branch ("cached" /
# "computed" / "fallback") in the envelope. The per-stack
# rounding reuses SourceUIState.source_ui_round_amount_state
# (N2641) -- GD calls it, it is not re-ported. The zero
# filter runs AFTER rounding, in order. The super fallback
# result is never cached (Java returns it without assigning
# the memo). Third of the three UnitType methods
# (UnitType.java:1408), after getFirstRequirements in Java
# order, before the generated bridges.
# LIVE CONSEQUENCE: DORMANT live today.
# researchRequirements() is a read, not per-tick, and no
# caller reads the new function today (the C1 requirements
# chain and the tech-tree consumer are not ported yet) ->
# live behavior does NOT change. No gameplay change: one
# pure function + register + test + proof only. NO driver
# UnitType.initPathType() (N2871, UnitType.java:
# 889-909): twin-register via original owner N2687
# (approved 2026-12-21); flowfield recomputes only
# when -1, pathCost only when null, the pathCost
# ternary has no flying branch (flying gets ground
# cost with none flowfield), naval beats
# allowLegStep in both, pathCostId is indexOf in
# costTypes with -1 clamped to 0.
static func source_unit_type_init_path_type_state(flowfield_path_type: int, path_cost: Variant, naval: bool, allow_leg_step: bool, flying: bool, hovering: bool, cost_types: Array) -> Dictionary:
	var new_flowfield: int = flowfield_path_type
	var flowfield_evaluated: bool = flowfield_path_type == -1
	if flowfield_evaluated:
		new_flowfield = 2 if naval else 1 if allow_leg_step else 4 if flying else 5 if hovering else 0
	var new_path_cost: Variant = path_cost
	var path_cost_evaluated: bool = path_cost == null
	if path_cost_evaluated:
		new_path_cost = "ControlPathfinder.costNaval" if naval else "ControlPathfinder.costLegs" if allow_leg_step else "ControlPathfinder.costHover" if hovering else "ControlPathfinder.costGround"
	var path_cost_id: int = cost_types.find(new_path_cost)
	if path_cost_id == -1:
		path_cost_id = 0
	return {"flowfield_path_type": new_flowfield, "path_cost": new_path_cost, "path_cost_id": path_cost_id, "flowfield_evaluated": flowfield_evaluated, "path_cost_evaluated": path_cost_evaluated}

# UnitType.init() (N2881, UnitType.java:913-1130):
# twin-register via original owner N2800 (approved
# 2026-12-21); descriptor frame: type_desc carries the
# field values plus example instanceof flags, weapons
# carry precomputed range() and bullet flags. Ops run
# in Java order; defaults only fill unset (-1 / unset
# sound / null) fields, the water preset runs before
# initPathType, singleTarget uses the pre-mirror weapon
# count, mirror copies double reload and recoilTime
# after the recoil default, boost+flying command legs
# can add duplicates, estimateDps and the sample
# constructor run last.
static func source_unit_type_init_state(type_desc: Dictionary, weapons: Array, abilities: Array, commands: Array, stances: Array, engines: Array) -> Dictionary:
	var ops: Array = [{"op": "super_init"}, {"op": "constructor_get"}, {"op": "check_entity_mapping"}]
	var hit_size: float = float(type_desc.get("hit_size", 6.0))
	var allow_leg_step: bool = (type_desc.get("example_is_legs") == true) or (type_desc.get("example_is_crawl") == true)
	var naval: bool = (type_desc.get("naval") == true)
	var can_drown: bool = (type_desc.get("can_drown", true) == true)
	var emit_walk_sound: bool = (type_desc.get("emit_walk_sound", true) == true)
	var omni_movement: bool = (type_desc.get("omni_movement", true) == true)
	var immunities_added: Array = []
	var shadow_elevation: float = float(type_desc.get("shadow_elevation", -1.0))
	if type_desc.get("example_is_water_move") or type_desc.get("example_is_water_crawl"):
		naval = true
		can_drown = false
		emit_walk_sound = false
		omni_movement = false
		immunities_added.append("StatusEffects.wet")
		if shadow_elevation < 0.0:
			shadow_elevation = 0.11
	ops.append({"op": "init_path_type"})
	var flying: bool = (type_desc.get("flying") == true)
	var env_enabled: int = int(type_desc.get("env_enabled", 1))
	if flying:
		env_enabled = env_enabled | 2
	var death_sound: Variant = type_desc.get("death_sound", "Sounds.unset")
	if death_sound == "Sounds.unset":
		death_sound = "Sounds.unitExplode1" if hit_size < 12.0 else "Sounds.unitExplode2" if hit_size < 22.0 else "Sounds.unitExplode3"
	var wreck_sound: Variant = type_desc.get("wreck_sound", "Sounds.unset")
	if wreck_sound == "Sounds.unset":
		wreck_sound = "Sounds.wreckFallBig" if hit_size >= 22.0 else "Sounds.wreckFall"
	var light_radius: float = float(type_desc.get("light_radius", -1.0))
	if light_radius == -1.0:
		light_radius = maxf(60.0, hit_size * 2.3)
	var auto_find_target: bool = (type_desc.get("auto_find_target", true) == true)
	if auto_find_target:
		var slows: bool = false
		for weapon in weapons:
			if float(weapon.get("shoot_status_speed_multiplier", 1.0)) < 0.99:
				slows = true
		auto_find_target = not slows or (type_desc.get("always_shoot_when_moving") == true)
	var flying_layer: float = float(type_desc.get("flying_layer", -1.0))
	if flying_layer < 0.0:
		flying_layer = 90.0 if type_desc.get("low_altitude") else 115.0
	var clip_size: float = maxf(float(type_desc.get("clip_size", -1.0)), light_radius * 1.1)
	var single_target: bool = (type_desc.get("single_target") == true) or (weapons.size() <= 1 and not type_desc.get("force_multi_target"))
	var item_capacity: int = int(type_desc.get("item_capacity", -1))
	if item_capacity < 0:
		item_capacity = maxi((int(hit_size * 4.0) / 10) * 10, 10)
	var margin: float = 4.0
	var range_value: float = float(type_desc.get("range", -1.0))
	var max_range: float = float(type_desc.get("max_range", -1.0))
	if range_value < 0.0:
		range_value = INF
		for weapon in weapons:
			if not weapon.get("use_attack_range", true):
				continue
			range_value = minf(range_value, float(weapon.get("range", 0.0)) - margin)
			max_range = maxf(max_range, float(weapon.get("range", 0.0)) - margin)
	if max_range < 0.0:
		max_range = maxf(0.0, range_value)
		for weapon in weapons:
			if not weapon.get("use_attack_range", true):
				continue
			max_range = maxf(max_range, float(weapon.get("range", 0.0)) - margin)
	var fog_radius: float = float(type_desc.get("fog_radius", -1.0))
	if fog_radius < 0.0:
		fog_radius = maxf(58.0 * 3.0, hit_size * 2.0) / 8.0
	var has_attack_range: bool = false
	for weapon in weapons:
		if weapon.get("use_attack_range", true):
			has_attack_range = true
	if not has_attack_range:
		if range_value < 0.0 or range_value == INF:
			range_value = float(type_desc.get("mine_range", 70.0))
		if max_range < 0.0 or max_range == INF:
			max_range = float(type_desc.get("mine_range", 70.0))
	var mech_stride: float = float(type_desc.get("mech_stride", -1.0))
	if mech_stride < 0.0:
		mech_stride = 4.0 + (hit_size - 8.0) / 2.1
	var segment_spacing: float = float(type_desc.get("segment_spacing", -1.0))
	if segment_spacing < 0.0:
		segment_spacing = hit_size
	var aim_dst: float = float(type_desc.get("aim_dst", -1.0))
	if aim_dst < 0.0:
		var any_fixed: bool = false
		for weapon in weapons:
			if not weapon.get("rotate", true):
				any_fixed = true
		aim_dst = hit_size * 2.0 if any_fixed else hit_size / 2.0
	var step_shake: float = float(type_desc.get("step_shake", -1.0))
	var mech_step_particles: bool = (type_desc.get("mech_step_particles") == true)
	if step_shake < 0.0:
		step_shake = float(int((hit_size - 11.0) / 9.0 + 16384.5) - 16384)
		mech_step_particles = hit_size > 15.0
	var out_engines: Array = engines.duplicate()
	if float(type_desc.get("engine_size", 0.0)) > 0.0:
		out_engines.append({"x": 0.0, "y": -float(type_desc.get("engine_offset", 0.0)), "radius": float(type_desc.get("engine_size")), "rotation": -90.0})
	var tread_effect: Variant = type_desc.get("tread_effect")
	if tread_effect == null:
		tread_effect = {"lifetime": 50.0, "layer": 20.0}
	var mine_beam_offset: float = float(type_desc.get("mine_beam_offset", -INF))
	if mine_beam_offset == -INF:
		mine_beam_offset = hit_size / 2.0
	for ability in abilities:
		ops.append({"op": "ability_init", "ability": ability})
	var mapped: Array = []
	for weapon in weapons:
		var entry: Dictionary = weapon.duplicate()
		if float(entry.get("recoil_time", -1.0)) < 0.0:
			entry["recoil_time"] = float(entry.get("reload", 0.0))
		mapped.append(entry)
		if entry.get("mirror"):
			var copy: Dictionary = entry.duplicate()
			copy["flipped"] = true
			mapped.append(copy)
			entry["recoil_time"] = float(entry.get("recoil_time")) * 2.0
			copy["recoil_time"] = float(copy.get("recoil_time")) * 2.0
			entry["reload"] = float(entry.get("reload", 0.0)) * 2.0
			copy["reload"] = float(copy.get("reload", 0.0)) * 2.0
			entry["other_side"] = mapped.size() - 1
			copy["other_side"] = mapped.size() - 2
	for i in range(mapped.size()):
		ops.append({"op": "weapon_init", "index": i})
	var can_heal: bool = false
	var can_attack: bool = false
	for weapon in mapped:
		if weapon.get("bullet_heals"):
			can_heal = true
		if not weapon.get("no_attack"):
			can_attack = true
	var out_commands: Array = commands.duplicate()
	if out_commands.size() == 0:
		out_commands.append("UnitCommand.moveCommand")
		if type_desc.get("allowed_in_payloads"):
			out_commands.append("UnitCommand.enterPayloadCommand")
		if type_desc.get("can_boost"):
			if float(type_desc.get("build_speed", -1.0)) > 0.0:
				out_commands.append("UnitCommand.rebuildCommand")
				out_commands.append("UnitCommand.assistCommand")
			if int(type_desc.get("mine_tier", 0)) > 0:
				out_commands.append("UnitCommand.mineCommand")
		if flying:
			if can_heal:
				out_commands.append("UnitCommand.repairCommand")
			if float(type_desc.get("build_speed", -1.0)) > 0.0:
				out_commands.append("UnitCommand.rebuildCommand")
				out_commands.append("UnitCommand.assistCommand")
			if int(type_desc.get("mine_tier", 0)) > 0:
				out_commands.append("UnitCommand.mineCommand")
			if type_desc.get("example_is_payload"):
				out_commands.append("UnitCommand.loadUnitsCommand")
				out_commands.append("UnitCommand.loadBlocksCommand")
				out_commands.append("UnitCommand.unloadPayloadCommand")
				out_commands.append("UnitCommand.loopPayloadCommand")
	var default_command: Variant = type_desc.get("default_command")
	if default_command == null and out_commands.size() > 0:
		default_command = out_commands[0]
	var out_stances: Array = stances.duplicate()
	if out_stances.size() == 0:
		if can_attack:
			out_stances.append_array(["UnitStance.stop", "UnitStance.holdFire", "UnitStance.pursueTarget", "UnitStance.patrol"])
			if not flying:
				out_stances.append("UnitStance.ram")
			if type_desc.get("can_boost"):
				out_stances.append("UnitStance.boost")
		else:
			out_stances.append_array(["UnitStance.stop", "UnitStance.patrol"])
	ops.append({"op": "estimate_dps"})
	ops.append({"op": "sample_constructor_get"})
	return {"ops": ops, "allow_leg_step": allow_leg_step, "naval": naval, "can_drown": can_drown, "emit_walk_sound": emit_walk_sound, "omni_movement": omni_movement, "immunities_added": immunities_added, "shadow_elevation": shadow_elevation, "env_enabled": env_enabled, "death_sound": death_sound, "wreck_sound": wreck_sound, "light_radius": light_radius, "auto_find_target": auto_find_target, "flying_layer": flying_layer, "clip_size": clip_size, "single_target": single_target, "item_capacity": item_capacity, "range": range_value, "max_range": max_range, "fog_radius": fog_radius, "mech_stride": mech_stride, "segment_spacing": segment_spacing, "aim_dst": aim_dst, "step_shake": step_shake, "mech_step_particles": mech_step_particles, "engines": out_engines, "tread_effect": tread_effect, "mine_beam_offset": mine_beam_offset, "weapons": mapped, "can_heal": can_heal, "can_attack": can_attack, "commands": out_commands, "default_command": default_command, "stances": out_stances}

# tick call site.
static func source_unit_type_research_requirements_state(cached_requirements: Variant, stacks: Variant, research_cost_multiplier: float, super_requirements: Variant) -> Dictionary:
	if cached_requirements != null:
		return {"requirements": cached_requirements, "cached_requirements": cached_requirements, "branch": "cached"}
	if stacks == null:
		return {"requirements": super_requirements, "cached_requirements": null, "branch": "fallback"}
	var out: Array = []
	for stack in stacks:
		var entry: Dictionary = stack if stack is Dictionary else {}
		var amount: int = int(float(entry.get("amount", 0)) * research_cost_multiplier)
		var rounded: int = int(SourceUIState.source_ui_round_amount_state(amount).get("rounded", amount))
		if rounded > 0:
			out.append({"item": entry.get("item"), "amount": rounded})
	return {"requirements": out, "cached_requirements": out, "branch": "computed"}

# UnitType.sense(LAccess) (N2674, UnitType.java:1433-1445): a
# switch over the sensor -- health/maxHealth, armor, range in
# tiles, size in tiles, item capacity, speed in tiles per second,
# payload capacity in tiles (zero when the sample unit is not a
# payload carrier), logic id, NaN otherwise. Frame: the sensor
# name plus the precomputed field values; the range arrives
# already converted to tiles (the World.conv call-line is not
# quoted or ported here) and GD does the size, speed and payload
# divisions itself. The live UnitType and its sample unit are
# never carried into the frame. Third of the three N2674 bundled
# sense() overrides, after researchRequirements (1408) in Java
# order, before the UnitEngine copy. senseObject() is NOT ported
# here (twin via N1365).
static func source_unit_type_sense_state(sensor: String, health: float, armor: float, max_range_tiles: float, hit_size: float, tilesize: float, item_capacity: int, speed: float, sample_is_payloadc: bool, payload_capacity: float, tile_payload: float, logic_id: int) -> Dictionary:
	match sensor:
		"health", "maxHealth":
			return {"sense": health}
		"armor":
			return {"sense": armor}
		"range":
			return {"sense": max_range_tiles}
		"size":
			return {"sense": hit_size / tilesize}
		"itemCapacity":
			return {"sense": float(item_capacity)}
		"speed":
			return {"sense": speed * 60.0 / tilesize}
		"payloadCapacity":
			return {"sense": payload_capacity / tile_payload if sample_is_payloadc else 0.0}
		"id":
			return {"sense": float(logic_id)}
		_:
			return {"sense": NAN}

# UnitType.senseObject(LAccess) (N2864, UnitType.java:1448-1451): twin-register
# via original owner N1365 (approved 2026-12-21); the name
# sensor returns the name field, every other sensor the
# noSensed sentinel by identity.
static func source_unit_type_sense_object_state(sensor: String, content_name: Variant, no_sensed: Variant) -> Dictionary:
	return {"sense_object": content_name if sensor == "name" else no_sensed}

# UnitType.setEnginesMirror(UnitEngine...) (N2687,
# UnitType.java:1459-1469): appends each base engine
# as-is, then its copy with x negated and rotation
# mirrored, wrapped by a full turn when negative.
# The frame carries the existing engines and the
# varargs array as field dicts; the copy reuses the
# ported UnitEngine.copy below. Sixth of the six
# N2687 bundled methods, after sense (1433).
# TRAP (aliasing): the base dict is aliased into
# the result; only the mirror is a distinct copy.
# TRAP (zero sign): negating a zero x flips its
# sign; rotation 180 mirrors to positive zero.
static func source_unit_type_set_engines_mirror_state(engines: Array, array: Array) -> Dictionary:
	var result: Array = engines.duplicate()
	for base in array:
		result.append(base)
		var engine: Dictionary = source_unit_engine_copy_state(base.get("x"), base.get("y"), base.get("radius"), base.get("rotation"))
		engine["x"] = -float(engine.get("x"))
		engine["rotation"] = 180.0 - float(engine.get("rotation"))
		if float(engine.get("rotation")) < 0.0:
			engine["rotation"] = float(engine.get("rotation")) + 360.0
		result.append(engine)
	return {"engines": result}

# UnitType.UnitEngine.copy() (N2668, UnitType.java:2057-2059):
#     public UnitEngine copy(){
#         try{
#             return (UnitEngine)clone();
#         }catch(CloneNotSupportedException awful){
#             throw new RuntimeException("fantastic", awful);
#         }
#     }
# Frame: clone() copies the four fields (x, y, radius, rotation --
# UnitType.java:2007, set by the constructor at 2010-2014); the frame
# supplies the four precomputed field values and GD returns them as a
# Dictionary. The catch branch is not modeled: a GD copy of four plain
# floats cannot fail, so there is no failure mode to port. The live
# UnitEngine is never carried into the frame.
# After researchRequirements (1408) in Java order, before the
# generated bridges.
static func source_unit_engine_copy_state(x: float, y: float, radius: float, rotation: float) -> Dictionary:
	return {"x": x, "y": y, "radius": radius, "rotation": rotation}

# UnitType.applyOutlineColor/applyColor (N2827,
# UnitType.java:1982-2002): entity-descriptor frame;
# Draw side effects are descriptor ops in exact Java
# order. Arc Color.mul(float) scales RGB only (alpha
# kept) then clamps; short-circuit evaluated flags pin
# floor/overlays checks. After engine copy in this
# home, before the generated bridges.
static func _unit_type_color_mul_rgb(color: Color, scale: float) -> Color:
	return Color(clampf(color.r * scale, 0.0, 1.0), clampf(color.g * scale, 0.0, 1.0), clampf(color.b * scale, 0.0, 1.0), color.a)


static func source_unit_type_apply_outline_color_state(drown_time: float, floor_present: bool, map_color: Color) -> Dictionary:
	var ops: Array = []
	var floor_checked := false
	if drown_time > 0.0:
		floor_checked = true
		if floor_present:
			ops.append(["draw_color", Color.WHITE, _unit_type_color_mul_rgb(map_color, 0.8), drown_time * 0.9])
	return {"ops": ops, "floor_checked": floor_checked}


static func source_unit_type_apply_color_state(heal_flash: bool, heal_color: Color, heal_time: float, hit_time: float, tmp_c1: Color, drown_time: float, floor_present: bool, map_color: Color, renderer_present: bool, overlays_present: bool) -> Dictionary:
	var ops: Array = [["draw_color_reset"]]
	var c1: Color = tmp_c1
	if heal_flash:
		c1 = Color.WHITE.lerp(heal_color, clampf(heal_time - hit_time, 0.0, 1.0))
	var mixcol_alpha: float = maxf(hit_time, clampf(heal_time, 0.0, 1.0) if heal_flash else 0.0)
	ops.append(["mixcol", c1, mixcol_alpha])
	var floor_checked := false
	if drown_time > 0.0:
		floor_checked = true
		if floor_present:
			c1 = _unit_type_color_mul_rgb(map_color, 0.83)
			ops.append(["mixcol", c1, drown_time * 0.9])
	var overlays_checked := false
	if renderer_present:
		overlays_checked = true
		if overlays_present:
			ops.append(["check_apply_selection"])
	return {"ops": ops, "tmp_c1": c1, "mixcol_alpha": mixcol_alpha, "floor_checked": floor_checked, "overlays_checked": overlays_checked}

# UnitType.cellColor(Unit) (N2842, UnitType.java:
# 1797-1800): entity-descriptor frame confirmed by
# main thread at numbering. f is healthf clamped
# to [0,1] with Java NaN propagation; amount is
# f + absin(time, max(f*5, 1), 1-f) where arc
# absin(in, scl, mag) = (sin(in/(scl*2))*mag+mag)/2;
# color lerps black toward the team color, alpha
# included. After applyColor in this home (Java
# cellColor 1797 precedes applyColor 1982, kept
# with the N2827 color family), before the
# generated bridges.
static func source_unit_type_cell_color_state(healthf: float, team_color: Color, time: float) -> Dictionary:
	var f: float = NAN if is_nan(healthf) else clampf(healthf, 0.0, 1.0)
	var scl: float = NAN if is_nan(f) else maxf(f * 5.0, 1.0)
	var absin: float = (sin(time / (scl * 2.0)) * (1.0 - f) + (1.0 - f)) / 2.0
	var amount: float = f + absin
	var color: Color = Color(NAN, NAN, NAN, NAN) if is_nan(amount) else Color.BLACK.lerp(team_color, amount)
	return {"color": color, "f": f, "absin": absin, "amount": amount, "scl": scl}

# UnitType.setStats/load/getRegionsToOutline
# (N2848, UnitType.java:788-851/1149-1215):
# entity/atlas descriptor frame confirmed at
# numbering; stats/atlas side effects are ops in
# exact Java order, conditional branches keep
# short-circuit evaluated flags. After cellColor
# in this home, before the generated bridges.
static func source_unit_type_set_stats_state(type_desc: Dictionary, tilesize: float) -> Dictionary:
	var ops: Array = []
	ops.append(["health", type_desc.get("health")])
	ops.append(["armor", type_desc.get("armor")])
	ops.append(["speed", type_desc.get("speed") * 60.0 / tilesize, "tilesSecond"])
	ops.append(["size", ["squared", type_desc.get("hit_size") / tilesize, "blocks"]])
	ops.append(["itemCapacity", type_desc.get("item_capacity")])
	ops.append(["range", type_desc.get("range_text"), "blocks"])
	if type_desc.get("crush_damage") > 0.0:
		ops.append(["crushDamage", type_desc.get("crush_damage") * 60.0 * 5.0, "perSecond"])
	var leg_splash_range_checked := false
	if type_desc.get("leg_splash_damage") > 0.0:
		leg_splash_range_checked = true
		if type_desc.get("leg_splash_range") > 0.0:
			ops.append(["legSplashDamage", type_desc.get("leg_splash_text").replace("[stat]", "[white]") + " " + type_desc.get("per_leg_localized")])
	ops.append(["targetsAir", type_desc.get("target_air")])
	ops.append(["targetsGround", type_desc.get("target_ground")])
	if type_desc.get("abilities_any"):
		ops.append(["abilities", type_desc.get("abilities_value")])
	ops.append(["flying", type_desc.get("flying")])
	var can_boost_checked := false
	var boosting_checked := false
	if not type_desc.get("flying"):
		can_boost_checked = true
		ops.append(["canBoost", type_desc.get("can_boost")])
		if type_desc.get("can_boost"):
			boosting_checked = true
			ops.append(["boostingSpeed", type_desc.get("boost_multiplier") * type_desc.get("speed") * 60.0 / tilesize, "tilesSecond"])
	if type_desc.get("mine_tier") >= 1:
		ops.append(["mineSpeed", type_desc.get("mine_speed"), "percent"])
		ops.append(["mineTier", type_desc.get("drillables_value")])
	if type_desc.get("build_speed") > 0.0:
		ops.append(["buildSpeed", type_desc.get("build_speed"), "percent"])
	if type_desc.get("sample_is_payloadc"):
		ops.append(["payloadCapacity", ["squared", sqrt(type_desc.get("payload_capacity") / (tilesize * tilesize)), "blocks"]])
	if type_desc.get("reqs") != null:
		ops.append(["buildCost", type_desc.get("reqs")])
	if type_desc.get("weapons_any"):
		ops.append(["weapons", type_desc.get("weapons_value")])
	if type_desc.get("immunities_size") > 0:
		ops.append(["immunities", type_desc.get("immunities_value")])
	return {"ops": ops, "leg_splash_range_checked": leg_splash_range_checked, "can_boost_checked": can_boost_checked, "boosting_checked": boosting_checked}


static func source_unit_type_load_state(type_desc: Dictionary, name: String) -> Dictionary:
	var ops: Array = [["super_load"]]
	for part in type_desc.get("parts"):
		ops.append(["part_load", part, name])
	for weapon in type_desc.get("weapons"):
		ops.append(["weapon_load", weapon])
	var regions: Dictionary = {}
	regions["region"] = name
	regions["preview_region"] = ["find", name + "-preview", name]
	regions["leg_region"] = name + "-leg"
	regions["joint_region"] = name + "-joint"
	regions["base_joint_region"] = name + "-joint-base"
	regions["foot_region"] = name + "-foot"
	regions["tread_region"] = name + "-treads"
	regions["item_circle_region"] = "ring-item"
	if type_desc.get("tread_found"):
		var tread_regions: Array = []
		for r in range(type_desc.get("tread_rects_length")):
			var row: Array = []
			for i in range(type_desc.get("tread_frames")):
				row.append(name + "-treads" + str(r) + "-" + str(i))
			tread_regions.append(row)
		regions["tread_regions"] = tread_regions
	else:
		regions["tread_regions"] = null
	regions["leg_base_region"] = ["find", name + "-leg-base", name + "-leg"]
	regions["base_region"] = name + "-base"
	regions["cell_region"] = ["find", name + "-cell", ["find", "power-cell"]]
	regions["mine_laser_region"] = "minelaser"
	regions["mine_laser_end_region"] = "minelaser-end"
	var settings_checked := false
	var linear_checked := false
	if type_desc.get("square_shape"):
		regions["soft_shadow_region"] = "square-shadow"
	elif type_desc.get("hit_size") <= 10.0:
		regions["soft_shadow_region"] = "particle"
	else:
		settings_checked = true
		if type_desc.get("settings_present"):
			linear_checked = true
			regions["soft_shadow_region"] = "particle" if type_desc.get("linear_setting") else "circle-shadow"
		else:
			regions["soft_shadow_region"] = "circle-shadow"
	regions["outline_region"] = name + "-outline"
	regions["shadow_region"] = type_desc.get("full_icon")
	var wreck_regions: Array = []
	for i in range(3):
		wreck_regions.append(name + "-wreck" + str(i))
	regions["wreck_regions"] = wreck_regions
	var segment_regions: Array = []
	var segment_outline_regions: Array = []
	var segment_cell_regions: Array = []
	for i in range(type_desc.get("segments")):
		segment_regions.append(name + "-segment" + str(i))
		segment_outline_regions.append(name + "-segment-outline" + str(i))
		segment_cell_regions.append(name + "-segment-cell" + str(i))
	regions["segment_regions"] = segment_regions
	regions["segment_outline_regions"] = segment_outline_regions
	regions["segment_cell_regions"] = segment_cell_regions
	var clip_size: float = NAN if is_nan(type_desc.get("region_width")) or is_nan(type_desc.get("clip_size")) else maxf(type_desc.get("region_width") * 2.0, type_desc.get("clip_size"))
	return {"ops": ops, "regions": regions, "clip_size": clip_size, "settings_checked": settings_checked, "linear_checked": linear_checked}


static func source_unit_type_get_regions_to_outline_state(weapons: Array, parts: Array, out: Array) -> Dictionary:
	var weapon_part_count := 0
	for weapon in weapons:
		for part in weapon.get("parts"):
			weapon_part_count += 1
			for outline in part.get("outlines"):
				out.append(outline)
	var part_count := 0
	for part in parts:
		part_count += 1
		for outline in part.get("outlines"):
			out.append(outline)
	return {"out": out, "weapon_part_count": weapon_part_count, "part_count": part_count}


# UnitType.drawShield(Unit) (N2957,
# UnitType.java:1645-1652): ops-descriptor
# pure-draw frame (precedent N2923/N2924).
# alpha = unit.shieldAlpha() first, radius =
# unit.hitSize() * 1.3; Fill.light args evaluate
# x, y, Lines.circleVertices(radius) =
# 11 + (int)(radius * 0.4f), radius, Color.clear,
# then Tmp.c2.set(unit.type.shieldColor(unit))
# .lerp(white, clamp(hitTime/2)).a(0.7*alpha):
# lerp alpha overwritten by a(). A null type or
# null shield color explodes after vertices are
# computed, Tmp.c2 keeping its prior value on
# the set(null) leg. Before drawShadow and the
# drawSoftShadow delegates (Java order).
static func source_unit_type_draw_shield_state(unit_null: bool, shield_alpha: float, hit_size: float, unit_x: float, unit_y: float, type_null: bool, shield_color_null: bool, shield_color: Color, hit_time: float, tmp_c2_prior: Variant, fill_light_throws: bool) -> Dictionary:
	if unit_null:
		return {"ops": [], "radius": null, "vertices": null, "color": null, "tmp_c2": tmp_c2_prior, "thrown_error": "NullPointerException", "thrown_stage": "shield_alpha"}
	var f32 := func(v: float) -> float: return PackedFloat32Array([v])[0]
	var radius: float = f32.call(hit_size * f32.call(1.3))
	var vertices: int = 11 + int(f32.call(radius * f32.call(0.4)))
	if type_null:
		return {"ops": [], "radius": radius, "vertices": vertices, "color": null, "tmp_c2": tmp_c2_prior, "thrown_error": "NullPointerException", "thrown_stage": "unit_type"}
	if shield_color_null:
		return {"ops": [], "radius": radius, "vertices": vertices, "color": null, "tmp_c2": tmp_c2_prior, "thrown_error": "NullPointerException", "thrown_stage": "tmp_c2_set"}
	var t: float = f32.call(hit_time / 2.0)
	var clamped: float = t if is_nan(t) else clampf(t, 0.0, 1.0)
	var color: Array = [f32.call(shield_color.r + f32.call((1.0 - shield_color.r) * clamped)), f32.call(shield_color.g + f32.call((1.0 - shield_color.g) * clamped)), f32.call(shield_color.b + f32.call((1.0 - shield_color.b) * clamped)), f32.call(f32.call(0.7) * shield_alpha)]
	var ops: Array = [["fill_light", unit_x, unit_y, vertices, radius, "clear", color]]
	if fill_light_throws:
		return {"ops": ops, "radius": radius, "vertices": vertices, "color": color, "tmp_c2": color, "thrown_error": "FillLightThrow", "thrown_stage": "fill_light"}
	return {"ops": ops, "radius": radius, "vertices": vertices, "color": color, "tmp_c2": color, "thrown_error": null, "thrown_stage": null}


# UnitType.drawShadow(Unit) (N2957,
# UnitType.java:1654-1666): ops-descriptor.
# TRAP (mutation in draw): shadowAlpha snaps
# to dest when negative, else approachDelta
# 0.11 * Time.delta toward dest; dest follows
# the floor canShadow field, a null floor
# exploding before the assignment so the old
# alpha survives. e = clamp(elevation,
# shadowElevation, 1) * shadowElevationScl *
# (1 - drownTime), offset shadowTX/TY = -12/-13
# recomputed in the rect call. Color alpha is
# Pal.shadow.a (0.22) * shadowAlpha; reset
# last, rect throw leaves the color stuck.
# After drawShield, before drawSoftShadow.
static func source_unit_type_draw_shadow_state(unit_null: bool, elevation: float, shadow_elevation: float, shadow_elevation_scl: float, drown_time: float, unit_x: float, unit_y: float, floor_null: bool, floor_can_shadow: bool, shadow_alpha: float, time_delta: float, shadow_region: Variant, unit_rotation: float, rect_throws: bool) -> Dictionary:
	if unit_null:
		return {"ops": [], "e": null, "x": null, "y": null, "dest": null, "shadow_alpha": null, "color_alpha": null, "rect_angle": null, "reset_called": false, "thrown_error": "NullPointerException", "thrown_stage": "unit_elevation"}
	var f32 := func(v: float) -> float: return PackedFloat32Array([v])[0]
	var clamped_e: float = elevation if is_nan(elevation) else clampf(elevation, shadow_elevation, 1.0)
	var e: float = f32.call(f32.call(clamped_e * shadow_elevation_scl) * f32.call(1.0 - drown_time))
	var x: float = f32.call(unit_x + f32.call(-12.0 * e))
	var y: float = f32.call(unit_y + f32.call(-13.0 * e))
	if floor_null:
		return {"ops": [], "e": e, "x": x, "y": y, "dest": null, "shadow_alpha": shadow_alpha, "color_alpha": null, "rect_angle": null, "reset_called": false, "thrown_error": "NullPointerException", "thrown_stage": "floor_can_shadow"}
	var dest: float = 1.0 if floor_can_shadow else 0.0
	var new_alpha: float
	if shadow_alpha < 0.0:
		new_alpha = dest
	else:
		var step: float = f32.call(time_delta * f32.call(0.11))
		var diff: float = f32.call(dest - shadow_alpha)
		var clamped_diff: float = diff if is_nan(diff) else clampf(diff, -step, step)
		new_alpha = f32.call(shadow_alpha + clamped_diff)
	var color_alpha: float = f32.call(f32.call(0.22) * new_alpha)
	var rect_angle: float = f32.call(unit_rotation - 90.0)
	var ops: Array = [["draw_color", "shadow", color_alpha], ["draw_rect", shadow_region, x, y, rect_angle]]
	if rect_throws:
		return {"ops": ops, "e": e, "x": x, "y": y, "dest": dest, "shadow_alpha": new_alpha, "color_alpha": color_alpha, "rect_angle": rect_angle, "reset_called": false, "thrown_error": "DrawRectThrow", "thrown_stage": "draw_rect"}
	ops.append(["draw_reset"])
	return {"ops": ops, "e": e, "x": x, "y": y, "dest": dest, "shadow_alpha": new_alpha, "color_alpha": color_alpha, "rect_angle": rect_angle, "reset_called": true, "thrown_error": null, "thrown_stage": null}


# UnitType.drawSoftShadow(Unit) (N2921,
# UnitType.java:1668-1670): delegate descriptor
# inserting the default alpha of exactly 1; the
# unit is forwarded untouched. TRAP (forward
# first): a null unit is forwarded and only
# explodes inside the callee at its x read, so
# the forward op is recorded before the throw.
# After getRegionsToOutline in this home,
# before the alpha overload (Java order).
static func source_unit_type_draw_soft_shadow_state(unit: Variant, delegate_throws: bool) -> Dictionary:
	var ops: Array = [["draw_soft_shadow", unit, 1.0]]
	if unit == null:
		return {"ops": ops, "alpha_forwarded": 1.0, "thrown_error": "NullPointerException", "thrown_stage": "delegate_unit_x"}
	if delegate_throws:
		return {"ops": ops, "alpha_forwarded": 1.0, "thrown_error": "DelegateThrow", "thrown_stage": "delegate"}
	return {"ops": ops, "alpha_forwarded": 1.0, "thrown_error": null, "thrown_stage": null}


# UnitType.drawSoftShadow(Unit, float) (N2921,
# UnitType.java:1672-1674): delegate descriptor
# reading x, y, rotation in argument order and
# forwarding alpha verbatim. TRAP (no clamp, no
# adjust): alpha above one or negative passes
# through, rotation is not reduced by 90 and
# alpha is not scaled -- both adjustments live
# in the unported four-arg callee. A null unit
# throws at the x read before alpha is read.
static func source_unit_type_draw_soft_shadow_alpha_state(unit_null: bool, unit_x: float, unit_y: float, unit_rotation: float, alpha: float, delegate_throws: bool) -> Dictionary:
	if unit_null:
		return {"ops": [], "alpha_forwarded": null, "rotation_forwarded": null, "thrown_error": "NullPointerException", "thrown_stage": "unit_x"}
	var ops: Array = [["draw_soft_shadow_xy", unit_x, unit_y, unit_rotation, alpha]]
	if delegate_throws:
		return {"ops": ops, "alpha_forwarded": alpha, "rotation_forwarded": unit_rotation, "thrown_error": "DelegateThrow", "thrown_stage": "delegate"}
	return {"ops": ops, "alpha_forwarded": alpha, "rotation_forwarded": unit_rotation, "thrown_error": null, "thrown_stage": null}


# UnitType.drawSoftShadow(float, float, float,
# float) (N2957, UnitType.java:1676-1682):
# ops-descriptor; the real body behind the two
# N2921 delegates. Draw.color(0, 0, 0,
# 0.4 * alpha) first with alpha unclamped, so
# a null region explodes at region.width after
# the color is set. size = max(region.width,
# region.height) * region.scl() (scale *
# Draw.scl) * softShadowScl; rect size * 1.6 *
# Draw.xscl/yscl at rotation - 90; reset last,
# rect throw leaves the color stuck. After the
# alpha delegate, before drawTrail.
static func source_unit_type_draw_soft_shadow_xy_state(x: float, y: float, rotation: float, alpha: float, region_null: bool, region_width: int, region_height: int, region_scale: float, draw_scl: float, soft_shadow_scl: float, soft_shadow_region: Variant, draw_xscl: float, draw_yscl: float, rect_throws: bool) -> Dictionary:
	var f32 := func(v: float) -> float: return PackedFloat32Array([v])[0]
	var color_alpha: float = f32.call(f32.call(0.4) * alpha)
	var ops: Array = [["draw_color", 0.0, 0.0, 0.0, color_alpha]]
	if region_null:
		return {"ops": ops, "color_alpha": color_alpha, "size": null, "rect_width": null, "rect_height": null, "rect_angle": null, "reset_called": false, "thrown_error": "NullPointerException", "thrown_stage": "region_width"}
	var size: float = f32.call(f32.call(float(maxi(region_width, region_height)) * f32.call(region_scale * draw_scl)) * soft_shadow_scl)
	var rect_width: float = f32.call(f32.call(size * f32.call(1.6)) * draw_xscl)
	var rect_height: float = f32.call(f32.call(size * f32.call(1.6)) * draw_yscl)
	var rect_angle: float = f32.call(rotation - 90.0)
	ops.append(["draw_rect", soft_shadow_region, x, y, rect_width, rect_height, rect_angle])
	if rect_throws:
		return {"ops": ops, "color_alpha": color_alpha, "size": size, "rect_width": rect_width, "rect_height": rect_height, "rect_angle": rect_angle, "reset_called": false, "thrown_error": "DrawRectThrow", "thrown_stage": "draw_rect"}
	ops.append(["draw_reset"])
	return {"ops": ops, "color_alpha": color_alpha, "size": size, "rect_width": rect_width, "rect_height": rect_height, "rect_angle": rect_angle, "reset_called": true, "thrown_error": null, "thrown_stage": null}


# UnitType.drawTrail(Unit) (N2950,
# UnitType.java:1718-1724): ops-descriptor
# pure-draw frame (precedent N2923/N2924).
# TRAP (mutation): a null trail creates
# Trail(trailLength) assigned into the unit
# before color resolution, so the assignment
# survives a team-color NPE. TRAP (fallback):
# trailColor null reads unit.team.color, team
# untouched otherwise. Width is float32
# stepwise: (engineSize + absin(time, 2,
# engineSize/4) * elevationFactor) * trailScl,
# arc absin(in, scl, mag) =
# (sin(in/(scl*2))*mag + mag)/2. After
# drawSoftShadow alpha (Java 1672), before
# drawCell (Java order).
static func source_unit_type_draw_trail_state(unit_null: bool, trail_present: bool, trail_length: int, trail_color: Variant, team_null: bool, team_color: Variant, engine_size: float, time: float, use_engine_elevation: bool, unit_elevation: float, trail_scl: float, draw_throws: bool) -> Dictionary:
	if unit_null:
		return {"ops": [], "trail_created": false, "color_used": null, "width": null, "thrown_error": "NullPointerException", "thrown_stage": "unit_trail"}
	var ops: Array = []
	var trail_created := false
	if not trail_present:
		ops.append(["trail_create", trail_length])
		trail_created = true
	var color_used: Variant = trail_color
	if trail_color == null:
		if team_null:
			return {"ops": ops, "trail_created": trail_created, "color_used": null, "width": null, "thrown_error": "NullPointerException", "thrown_stage": "team_color"}
		color_used = team_color
	var f32 := func(v: float) -> float: return PackedFloat32Array([v])[0]
	var mag: float = f32.call(engine_size / 4.0)
	var absin: float = f32.call((f32.call(sin(f32.call(time / 4.0))) * mag + mag) / 2.0)
	var factor: float = unit_elevation if use_engine_elevation else 1.0
	var width: float = f32.call(f32.call(engine_size + f32.call(absin * factor)) * trail_scl)
	ops.append(["trail_draw", color_used, width])
	if draw_throws:
		return {"ops": ops, "trail_created": trail_created, "color_used": color_used, "width": width, "thrown_error": "TrailDrawThrow", "thrown_stage": "trail_draw"}
	return {"ops": ops, "trail_created": trail_created, "color_used": color_used, "width": width, "thrown_error": null, "thrown_stage": null}


# UnitType.drawCell(Unit) (N2950,
# UnitType.java:1789-1795): ops-descriptor.
# applyColor first, Draw.color(cellColor(unit)),
# rect at rotation - 90, reset last with no
# try-finally -- any throw cuts the rest and
# reset never runs. After drawTrail, before
# drawLight (Java order).
static func source_unit_type_draw_cell_state(unit_null: bool, apply_color_throws: bool, cell_color: Variant, cell_color_throws: bool, cell_region: Variant, unit_x: float, unit_y: float, unit_rotation: float, rect_throws: bool) -> Dictionary:
	var ops: Array = [["apply_color"]]
	if unit_null:
		return {"ops": ops, "rect_angle": null, "reset_called": false, "thrown_error": "NullPointerException", "thrown_stage": "apply_color"}
	if apply_color_throws:
		return {"ops": ops, "rect_angle": null, "reset_called": false, "thrown_error": "ApplyColorThrow", "thrown_stage": "apply_color"}
	if cell_color_throws:
		return {"ops": ops, "rect_angle": null, "reset_called": false, "thrown_error": "CellColorThrow", "thrown_stage": "cell_color"}
	ops.append(["draw_color", cell_color])
	var rect_angle: float = unit_rotation - 90.0
	ops.append(["draw_rect", cell_region, unit_x, unit_y, rect_angle])
	if rect_throws:
		return {"ops": ops, "rect_angle": rect_angle, "reset_called": false, "thrown_error": "DrawRectThrow", "thrown_stage": "draw_rect"}
	ops.append(["draw_reset"])
	return {"ops": ops, "rect_angle": rect_angle, "reset_called": true, "thrown_error": null, "thrown_stage": null}


# UnitType.drawLight(Unit) (N2950,
# UnitType.java:1802-1806): ops-descriptor.
# TRAP (guard order): lightRadius > 0 strict
# is read before the unit, so radius 0,
# negative or NaN is an absolute no-op even
# for a null unit. After drawCell, last
# UnitType draw method in this home.
static func source_unit_type_draw_light_state(unit_null: bool, light_radius: float, unit_x: float, unit_y: float, light_color: Variant, light_opacity: float, light_throws: bool) -> Dictionary:
	if not (light_radius > 0.0):
		return {"ops": [], "light_called": false, "thrown_error": null, "thrown_stage": null}
	if unit_null:
		return {"ops": [], "light_called": false, "thrown_error": "NullPointerException", "thrown_stage": "unit_x"}
	var ops: Array = [["drawf_light", unit_x, unit_y, light_radius, light_color, light_opacity]]
	if light_throws:
		return {"ops": ops, "light_called": true, "thrown_error": "DrawfLightThrow", "thrown_stage": "drawf_light"}
	return {"ops": ops, "light_called": true, "thrown_error": null, "thrown_stage": null}


static func generated_create_controller_bridge_state(controller_get: Callable, unit: Variant) -> Dictionary:
	var result: Variant = _generated_call(source_text.SOURCE_UNIT_TYPE_CREATE_CONTROLLER_GENERATED_METHOD, [controller_get, unit])
	var canonical := create_controller_state(controller_get, unit)
	return {"generated_owner": source_text.SOURCE_UNIT_TYPE_CREATE_CONTROLLER_GENERATED_OWNER, "result": result, "canonical": canonical, "matches": source_generated_class_runtime.generated_state_matches_canonical_subset(result, canonical)}

static func generated_has_weapons_bridge_state(weapons: Array) -> Dictionary:
	var result: Variant = _generated_call(source_text.SOURCE_UNIT_TYPE_HAS_WEAPONS_GENERATED_METHOD, [weapons])
	var canonical := has_weapons_state(weapons)
	return {"generated_owner": source_text.SOURCE_UNIT_TYPE_HAS_WEAPONS_GENERATED_OWNER, "result": result, "canonical": canonical, "matches": source_generated_class_runtime.generated_state_matches_canonical_subset(result, canonical)}

static func generated_targetable_bridge_state(type_targetable: bool, vulnerable_with_payloads: bool, unit_is_payloadc: bool, unit_has_payload: bool, unit: Variant, targeter: Variant) -> Dictionary:
	var result: Variant = _generated_call(source_text.SOURCE_UNIT_TYPE_TARGETABLE_GENERATED_METHOD, [type_targetable, vulnerable_with_payloads, unit_is_payloadc, unit_has_payload, unit, targeter])
	var canonical := targetable_state(type_targetable, vulnerable_with_payloads, unit_is_payloadc, unit_has_payload, unit, targeter)
	return {"generated_owner": source_text.SOURCE_UNIT_TYPE_TARGETABLE_GENERATED_OWNER, "result": result, "canonical": canonical, "matches": source_generated_class_runtime.generated_state_matches_canonical_subset(result, canonical)}

static func generated_killable_bridge_state(type_killable: bool, unit: Variant) -> Dictionary:
	var result: Variant = _generated_call(source_text.SOURCE_UNIT_TYPE_KILLABLE_GENERATED_METHOD, [type_killable, unit])
	var canonical := killable_state(type_killable, unit)
	return {"generated_owner": source_text.SOURCE_UNIT_TYPE_KILLABLE_GENERATED_OWNER, "result": result, "canonical": canonical, "matches": source_generated_class_runtime.generated_state_matches_canonical_subset(result, canonical)}

static func generated_hittable_bridge_state(type_hittable: bool, vulnerable_with_payloads: bool, unit_is_payloadc: bool, unit_has_payload: bool, unit: Variant) -> Dictionary:
	var result: Variant = _generated_call(source_text.SOURCE_UNIT_TYPE_HITTABLE_GENERATED_METHOD, [type_hittable, vulnerable_with_payloads, unit_is_payloadc, unit_has_payload, unit])
	var canonical := hittable_state(type_hittable, vulnerable_with_payloads, unit_is_payloadc, unit_has_payload, unit)
	return {"generated_owner": source_text.SOURCE_UNIT_TYPE_HITTABLE_GENERATED_OWNER, "result": result, "canonical": canonical, "matches": source_generated_class_runtime.generated_state_matches_canonical_subset(result, canonical)}

static func generated_get_unit_stances_bridge_state(controller_is_command_ai: bool, command_is_mine: bool, mine_floor: bool, mine_walls: bool, present_ores: Array, stances: Array, extra_stances: Array, out: Array) -> Dictionary:
	var args := [controller_is_command_ai, command_is_mine, mine_floor, mine_walls, present_ores, stances, extra_stances, out]
	var result: Variant = _generated_call(source_text.SOURCE_UNIT_TYPE_GET_UNIT_STANCES_GENERATED_METHOD, args)
	var canonical := get_unit_stances_state(controller_is_command_ai, command_is_mine, mine_floor, mine_walls, present_ores, stances, extra_stances, out)
	return {"generated_owner": source_text.SOURCE_UNIT_TYPE_GET_UNIT_STANCES_GENERATED_OWNER, "result": result, "canonical": canonical, "matches": source_generated_class_runtime.generated_state_matches_canonical_subset(result, canonical)}

static func generated_allow_stance_bridge_state(stance: Variant, controller_is_command_ai: bool, command_is_mine: bool, mine_floor: bool, mine_walls: bool, present_ores: Array, stances: Array, extra_stances: Array, out: Array) -> Dictionary:
	var args := [stance, controller_is_command_ai, command_is_mine, mine_floor, mine_walls, present_ores, stances, extra_stances, out]
	var result: Variant = _generated_call(source_text.SOURCE_UNIT_TYPE_ALLOW_STANCE_GENERATED_METHOD, args)
	var canonical := allow_stance_state(stance, controller_is_command_ai, command_is_mine, mine_floor, mine_walls, present_ores, stances, extra_stances, out)
	return {"generated_owner": source_text.SOURCE_UNIT_TYPE_ALLOW_STANCE_GENERATED_OWNER, "result": result, "canonical": canonical, "matches": source_generated_class_runtime.generated_state_matches_canonical_subset(result, canonical)}

static func generated_allow_command_bridge_state(commands: Array, command: Variant) -> Dictionary:
	var result: Variant = _generated_call(source_text.SOURCE_UNIT_TYPE_ALLOW_COMMAND_GENERATED_METHOD, [commands, command])
	var canonical := allow_command_state(commands, command)
	return {"generated_owner": source_text.SOURCE_UNIT_TYPE_ALLOW_COMMAND_GENERATED_OWNER, "result": result, "canonical": canonical, "matches": source_generated_class_runtime.generated_state_matches_canonical_subset(result, canonical)}

static func generated_update_bridge_state(unit: Variant) -> Dictionary:
	var result: Variant = _generated_call(source_text.SOURCE_UNIT_TYPE_UPDATE_GENERATED_METHOD, [unit])
	var canonical := update_state(unit)
	return {"generated_owner": source_text.SOURCE_UNIT_TYPE_UPDATE_GENERATED_OWNER, "result": result, "canonical": canonical, "matches": source_generated_class_runtime.generated_state_matches_canonical_subset(result, canonical)}

static func generated_update_payload_bridge_state(unit: Variant, unit_holder: Variant, building_holder: Variant) -> Dictionary:
	var result: Variant = _generated_call(source_text.SOURCE_UNIT_TYPE_UPDATE_PAYLOAD_GENERATED_METHOD, [unit, unit_holder, building_holder])
	var canonical := update_payload_state(unit, unit_holder, building_holder)
	return {"generated_owner": source_text.SOURCE_UNIT_TYPE_UPDATE_PAYLOAD_GENERATED_OWNER, "result": result, "canonical": canonical, "matches": source_generated_class_runtime.generated_state_matches_canonical_subset(result, canonical)}

static func generated_killed_bridge_state(unit: Variant) -> Dictionary:
	var result: Variant = _generated_call(source_text.SOURCE_UNIT_TYPE_KILLED_GENERATED_METHOD, [unit])
	var canonical := killed_state(unit)
	return {"generated_owner": source_text.SOURCE_UNIT_TYPE_KILLED_GENERATED_OWNER, "result": result, "canonical": canonical, "matches": source_generated_class_runtime.generated_state_matches_canonical_subset(result, canonical)}

static func generated_landed_bridge_state(unit: Variant) -> Dictionary:
	var result: Variant = _generated_call(source_text.SOURCE_UNIT_TYPE_LANDED_GENERATED_METHOD, [unit])
	var canonical := landed_state(unit)
	return {"generated_owner": source_text.SOURCE_UNIT_TYPE_LANDED_GENERATED_OWNER, "result": result, "canonical": canonical, "matches": source_generated_class_runtime.generated_state_matches_canonical_subset(result, canonical)}
