extends RefCounted
class_name SourceWeaponsCoreState

const source_weapon_defaults := preload("res://src/game/SourceWeaponDefaults.gd")
const source_math_state := preload("res://src/game/SourceMathState.gd")

const SOURCE_WEAPON_BASE_ROTATION_DEFAULT := source_weapon_defaults.BASE_ROTATION_DEFAULT

static func setup_mounts_state(weapon_states: Array) -> Dictionary:
	var mounts: Array = []
	for index in weapon_states.size():
		var weapon_state: Dictionary = weapon_states[index]
		mounts.append({
			"index": index,
			"weapon": str(weapon_state.get("weapon", "weapon%d" % index)),
			"call": "mounts[i] = def.weapons.get(i).mountType.get(def.weapons.get(i));",
			"constructor": "public WeaponMount(Weapon weapon){",
			"rotation": float(weapon_state.get("baseRotation", SOURCE_WEAPON_BASE_ROTATION_DEFAULT)),
		})
	return {
		"method": "void setupWeapons(UnitType def){",
		"array": "mounts = new WeaponMount[def.weapons.size];",
		"loop": "for(int i = 0; i < mounts.length; i++){",
		"mounts": mounts,
	}

# Weapon.hasStats (N2916, Weapon.java:171-173):
# accessor descriptor; the UnitType argument is
# never read, null included, only display returns.
static func source_weapon_has_stats_state(display: bool, unit_type: Variant) -> Dictionary:
	return {"has_stats": display, "display": display, "unit_type_ignored": true}

# Weapon.addStats (N2917, Weapon.java:175-186):
# presentation descriptor; two independent blocks
# then the ammo display always runs. The reload
# guard short-circuits left to right, the inaccuracy
# cast truncates toward zero, and the rate text is
# arc autoFixed truncation, not rounding.
static func _weapon_java_int_cast(value: float) -> int:
	if is_nan(value):
		return 0
	if value >= 2147483647.0:
		return 2147483647
	if value <= -2147483648.0:
		return -2147483648
	return int(value)

static func _weapon_auto_fixed_2(value: float) -> String:
	var scaled: float = PackedFloat32Array([PackedFloat32Array([value * 100.0])[0] + 0.001])[0]
	var v: float = PackedFloat32Array([float(_weapon_java_int_cast(scaled + 16384.0) - 16384) / 100.0])[0]
	var precision := 4
	if abs(float(_weapon_java_int_cast(v + 16384.0) - 16384) - v) < 0.0001:
		precision = 0
	elif abs(float(_weapon_java_int_cast(v * 10.0 + 16384.0) - 16384) - v * 10.0) < 0.0001:
		precision = 1
	elif abs(float(_weapon_java_int_cast(v * 100.0 + 16384.0) - 16384) - v * 100.0) < 0.0001:
		precision = 2
	elif abs(float(_weapon_java_int_cast(v * 1000.0 + 16384.0) - 16384) - v * 1000.0) < 0.0001:
		precision = 3
	var places: int = mini(2, precision)
	var negative := v < 0.0
	var dec := str(_weapon_java_int_cast(PackedFloat32Array([abs(v) * pow(10.0, places) + 0.0001])[0]))
	if places == 0:
		return ("-" if negative else "") + dec
	var decimal_position: int = dec.length() - places
	var out := "-" if negative else ""
	if decimal_position > 0:
		out += dec.substr(0, decimal_position) + "." + dec.substr(decimal_position)
	else:
		out += "0."
		while decimal_position < 0:
			out += "0"
			decimal_position += 1
		out += dec
	return out

static func source_weapon_add_stats_state(unit_type: Variant, table_null: bool, inaccuracy: float, stat_inaccuracy_localized: Variant, stat_degrees_localized: Variant, always_continuous: bool, reload: float, bullet: Variant, bullet_kill_shooter: Variant, stat_reload_localized: Variant, mirror: bool, shoot: Variant, shoot_shots: int, stat_per_second_localized: Variant) -> Dictionary:
	var ops: Array = []
	var inaccuracy_block := inaccuracy > 0.0
	var inaccuracy_int: Variant = null
	if inaccuracy_block:
		if table_null:
			return {"ops": ops, "inaccuracy_block": true, "inaccuracy_int": null, "reload_block": null, "auto_fixed": null, "ammo_displayed": false, "thrown_error": "NullPointerException", "thrown_stage": "table_row"}
		ops.append(["row"])
		inaccuracy_int = _weapon_java_int_cast(inaccuracy)
		ops.append(["add", "[lightgray]" + ("null" if stat_inaccuracy_localized == null else str(stat_inaccuracy_localized)) + ": [white]" + str(inaccuracy_int) + " " + ("null" if stat_degrees_localized == null else str(stat_degrees_localized))])
	var reload_block: Variant = false
	var auto_fixed: Variant = null
	if not always_continuous and reload > 0.0:
		if bullet == null:
			return {"ops": ops, "inaccuracy_block": inaccuracy_block, "inaccuracy_int": inaccuracy_int, "reload_block": null, "auto_fixed": null, "ammo_displayed": false, "thrown_error": "NullPointerException", "thrown_stage": "bullet_kill_shooter"}
		if bullet_kill_shooter != true:
			reload_block = true
			if table_null:
				return {"ops": ops, "inaccuracy_block": inaccuracy_block, "inaccuracy_int": inaccuracy_int, "reload_block": true, "auto_fixed": null, "ammo_displayed": false, "thrown_error": "NullPointerException", "thrown_stage": "table_row"}
			ops.append(["row"])
			if shoot == null:
				return {"ops": ops, "inaccuracy_block": inaccuracy_block, "inaccuracy_int": inaccuracy_int, "reload_block": true, "auto_fixed": null, "ammo_displayed": false, "thrown_error": "NullPointerException", "thrown_stage": "shoot_shots"}
			var rate: float = PackedFloat32Array([PackedFloat32Array([60.0 / reload])[0] * float(shoot_shots)])[0]
			auto_fixed = _weapon_auto_fixed_2(rate)
			ops.append(["add", "[lightgray]" + ("null" if stat_reload_localized == null else str(stat_reload_localized)) + ": " + ("2x " if mirror else "") + "[white]" + auto_fixed + " " + ("null" if stat_per_second_localized == null else str(stat_per_second_localized))])
	ops.append(["ammo_display", unit_type, bullet, table_null])
	return {"ops": ops, "inaccuracy_block": inaccuracy_block, "inaccuracy_int": inaccuracy_int, "reload_block": reload_block, "auto_fixed": auto_fixed, "ammo_displayed": true, "thrown_error": null, "thrown_stage": null}

static func source_weapon_dps_state(bullet_estimate_dps: float, reload: float, shoot_shots: int) -> Dictionary:
	# Weapon.dps() (Weapon.java:188-190,
	# `public float dps(){` /
	# `return (bullet.estimateDPS() / reload) * shoot.shots * 60f;`).
	# `bullet_estimate_dps` is the caller-computed
	# `bullet.estimateDPS()` (N2529,
	# `source_bullet_type_estimate_dps_state`, 13 params):
	# a float param, NOT called directly here -- calling
	# N2529 from inside this function would force all 13
	# bullet params into the Weapon signature (the
	# N2528/N2529/N2533 param-driven precedent: N2528 took
	# `peek_ammo_dps`, N2529 took `spawn_unit_dps` /
	# `despawn_unit_dps`, N2533 took `weapons_dps_sum`).
	# `reload` is the weapon reload in frames
	# (`public float reload = 1;`, Weapon.java:75 --
	# `RELOAD_DEFAULT := 1.0` in SourceWeaponDefaults.gd).
	# `shoot_shots` is the ShootPattern shot count
	# (`public int shots = 1;`,
	# ShootPattern.java:8-9, "amount of shots per
	# \"trigger pull\"" -- `SHOTS_DEFAULT := 1` in
	# SourceShootPatternDefaults.gd; the weapon holds
	# the pattern as
	# `public ShootPattern shoot = new ShootPattern();`
	# (Weapon.java:97). dps() has NO
	# cache (no `cachedDps` / `dpsEstimate` field in
	# Weapon.java -- unlike BulletType `cachedDps` and
	# UnitType `dpsEstimate`): it recomputes on every
	# call, so there is no `cached_dps` return key and no
	# `branch` key -- the single return key is `dps`.
	# dps() has NO `reload == 0` guard (only `addStats()`
	# Weapon.java:180 guards `reload > 0` for display):
	# the faithful port does not add one -- Java float /
	# 0 is Infinity, not a throw, and GDScript float /
	# 0.0 behaves the same.
	# LIVE CONSEQUENCE: DORMANT live today.
	# dps() is a read/estimate, not per-tick, and no
	# caller reads the new function today (N2533 still
	# takes `weapons_dps_sum` as a float param; wiring
	# N2533 -> N2534 is a separate consumer slice; C11
	# HUD / stats display reads `dps` in a later slice)
	# -> live behavior does NOT change. The only callers
	# in Java today are `UnitType.estimateDps()` via
	# `weapons.sumf(Weapon::dps)` (UnitType.java:1136)
	# and `addStats()` (Weapon.java:180-182, an inline
	# display formula, not a dps() call).
	return {"dps": (bullet_estimate_dps / reload) * float(shoot_shots) * 60.0}

static func source_weapon_shots_per_sec_state(reload: float, shoot_shots: int) -> Dictionary:
	# Weapon.shotsPerSec() (Weapon.java:192-194,
	# `public float shotsPerSec(){` /
	# `return shoot.shots * 60f / reload;`).
	# `reload` is the weapon reload in frames
	# (`public float reload = 1;`, Weapon.java:75 --
	# `RELOAD_DEFAULT := 1.0` in SourceWeaponDefaults.gd).
	# `shoot_shots` is the ShootPattern shot count
	# (`public int shots = 1;`,
	# ShootPattern.java:8-9, "amount of shots per
	# \"trigger pull\"" -- `SHOTS_DEFAULT := 1` in
	# SourceShootPatternDefaults.gd; the weapon holds
	# the pattern as
	# `public ShootPattern shoot = new ShootPattern();`
	# (Weapon.java:97). shotsPerSec() has NO
	# cache (no `cachedDps` / `dpsEstimate` field in
	# Weapon.java -- unlike BulletType `cachedDps` and
	# UnitType `dpsEstimate`): it recomputes on every
	# call, so there is no `cached_shots_per_sec`
	# return key and no `branch` key -- the single
	# return key is `shots_per_sec`.
	# shotsPerSec() has NO `reload == 0` guard (only
	# `addStats()` Weapon.java:180 guards `reload > 0`
	# for display): the faithful port does not add one
	# -- Java float / 0 is Infinity, not a throw, and
	# GDScript float / 0.0 behaves the same.
	# LIVE CONSEQUENCE: DORMANT live today.
	# shotsPerSec() is a read/estimate, not per-tick,
	# and no caller reads the new function today (no
	# Java caller outside Weapon itself; the C11 HUD /
	# stats display reads `shots_per_sec` in a later
	# slice) -> live behavior does NOT change.
	return {"shots_per_sec": float(shoot_shots) * 60.0 / reload}

static func source_weapon_draw_outline_state(outline_found: bool, unit_rotation: float, unit_x: float, unit_y: float, mount_recoil: float, mount_rotation: float, rotate: bool, base_rotation: float, recoil: float, recoil_pow: float, weapon_x: float, weapon_y: float, flip_sprite: bool) -> Dictionary:
	# Weapon.drawOutline() (Weapon.java:196-213,
	# `public void drawOutline(Unit unit, WeaponMount mount){` /
	# `if(!outlineRegion.found()) return;` /
	# `rotation = unit.rotation - 90,` /
	# `realRecoil = Mathf.pow(mount.recoil, recoilPow) * recoil,` /
	# `weaponRotation  = rotation + (rotate ? mount.rotation : baseRotation),` /
	# `wx = unit.x + Angles.trnsx(rotation, x, y) + Angles.trnsx(weaponRotation, 0, -realRecoil),` /
	# `wy = unit.y + Angles.trnsy(rotation, x, y) + Angles.trnsy(weaponRotation, 0, -realRecoil);` /
	# `Draw.xscl = -Mathf.sign(flipSprite);` /
	# `Draw.rect(outlineRegion, wx, wy, weaponRotation);` /
	# `Draw.xscl = 1f;`).
	# `outline_found` is a bool param: the guard is first in
	# Java, and the port mirrors the draw_team_top_state
	# precedent (SourceBuildingDrawState.gd:159-163, which
	# takes `team_region_found` as its first param and
	# returns `{"visible": false}` when the region is not
	# found) -- when the outline region is not found,
	# drawOutline() returns before computing anything, so
	# this function returns only `visible: false` and no
	# draw keys. The `Draw.xscl = 1f;` reset after Draw.rect
	# is render-state restore, not a return value -- the
	# returned `xscl` is the value drawOutline() sets before
	# the rect call. `xscl` is `-Mathf.sign(flipSprite)`;
	# arc Mathf.sign(boolean) (Mathf.java:203-205) is 1 if
	# true else -1, so xscl is -1.0 when flip_sprite is true
	# and +1.0 otherwise (NOT the float overload, which is
	# -1 if f < 0 else 1). The trns legs reuse the existing
	# port: no scalar trnsx/trnsy port exists, and
	# `source_angles_trns_vec` (SourceMathState.gd:140)
	# computes exactly Angles.trnsx/trnsy(angle, x, y)
	# (arc Angles.java:74-82, `rv.set(x, y).rotate(angle)`).
	# `mount_recoil` / `mount_rotation` are WeaponMount
	# fields (`public float rotation;` /
	# `public float recoil;`, WeaponMount.java:14/16).
	# `rotate` is the weapon flag (`public boolean rotate =
	# false;`, Weapon.java:45 -- `ROTATE_DEFAULT := false`
	# in SourceWeaponDefaults.gd); `base_rotation` is the
	# weapon start rotation (`public float baseRotation =
	# 0f;`, Weapon.java:49); `recoil` is the visual
	# knockback (`public float recoil = 1.5f;`,
	# Weapon.java:81); `recoil_pow` is the recoil power
	# curve (`public float recoilPow = 1.8f;`,
	# Weapon.java:87); `weapon_x` / `weapon_y` are the
	# weapon offsets (`public float x = 5f, y = 0f;`,
	# Weapon.java:93); `flip_sprite` is the render flip
	# flag (`public boolean flipSprite = false;`,
	# Weapon.java:41). The intermediates `rotation` /
	# `real_recoil` are NOT return keys -- they are encoded
	# in `outline_x` / `outline_y` / `weapon_rotation`.
	# LIVE CONSEQUENCE: DORMANT live today.
	# drawOutline() is draw code, rendering is outside the
	# game, and no caller reads the new function today (its
	# only Java caller is draw() when `top` is true,
	# Weapon.java:227-229, itself draw code; the draw()
	# port is a later slice) -> live behavior does NOT
	# change.
	if not outline_found:
		return {"visible": false}
	var rotation: float = unit_rotation - 90.0
	var real_recoil: float = pow(mount_recoil, recoil_pow) * recoil
	var weapon_rotation: float = rotation + (mount_rotation if rotate else base_rotation)
	var base_offset: Dictionary = source_math_state.source_angles_trns_vec(rotation, weapon_x, weapon_y)
	var recoil_offset: Dictionary = source_math_state.source_angles_trns_vec(weapon_rotation, 0.0, -real_recoil)
	var wx: float = unit_x + float(base_offset.get("x", 0.0)) + float(recoil_offset.get("x", 0.0))
	var wy: float = unit_y + float(base_offset.get("y", 0.0)) + float(recoil_offset.get("y", 0.0))
	var xscl: float = -1.0 if flip_sprite else 1.0
	return {"visible": true, "outline_x": wx, "outline_y": wy, "weapon_rotation": weapon_rotation, "xscl": xscl}

static func source_weapon_draw_state(z: float, unit_rotation: float, unit_x: float, unit_y: float, mount_recoil: float, mount_rotation: float, rotate: bool, base_rotation: float, recoil: float, recoil_pow: float, weapon_x: float, weapon_y: float, flip_sprite: bool, shadow: float, top: bool, region_found: bool, cell_region_found: bool, heat_region_found: bool, mount_heat: float, layer_offset: float, parts_count: int) -> Dictionary:
	# Weapon.draw() (Weapon.java:214-286,
	# `public void draw(Unit unit, WeaponMount mount){` /
	# `float z = Draw.z();` /
	# `Draw.z(z + layerOffset);` /
	# `rotation = unit.rotation - 90,` /
	# `realRecoil = Mathf.pow(mount.recoil, recoilPow) * recoil,` /
	# `weaponRotation  = rotation + (rotate ? mount.rotation : baseRotation),` /
	# `wx = unit.x + Angles.trnsx(rotation, x, y) + Angles.trnsx(weaponRotation, 0, -realRecoil),` /
	# `wy = unit.y + Angles.trnsy(rotation, x, y) + Angles.trnsy(weaponRotation, 0, -realRecoil);` /
	# `if(shadow > 0){` / `Drawf.shadow(wx, wy, shadow);` /
	# `if(top){` / `drawOutline(unit, mount);` /
	# `if(parts.size > 0){` /
	# `Draw.xscl *= -Mathf.sign(flipSprite);` /
	# `if(region.found()) Draw.rect(region, wx, wy, weaponRotation);` /
	# `if(cellRegion.found()){` /
	# `if(heatRegion.found() && mount.heat > 0){` /
	# `Draw.z(z);`).
	# draw() has NO early return (unlike drawOutline): every
	# branch returns all thirteen keys. `z` is the caller-passed
	# Draw.z() before the layer offset (`float z = Draw.z();`,
	# Weapon.java:214 -- the proof passes 0.0 for a fresh draw);
	# `z_draw` is `z + layerOffset` (`Draw.z(z + layerOffset);`,
	# Weapon.java:215 -- `public float layerOffset = 0f;`,
	# Weapon.java:127, "draw Z offset relative to the default
	# value"). The `Draw.z(z);` restore at the end is
	# render-state restore, not a return value. `shadow_drawn`
	# is `shadow > 0` (Weapon.java:224 -- `public float shadow
	# = -1f;`, Weapon.java:99, "radius of shadow drawn under
	# the weapon; <0 to disable"); `outline_called` is `top`
	# (Weapon.java:228-229 -- `public boolean top = true;`,
	# Weapon.java:51, "whether to draw the outline on top";
	# the drawOutline call body is already N2537's function,
	# only the flag is returned here). `has_parts` is
	# `parts_count > 0` (`if(parts.size > 0){`,
	# Weapon.java:232 -- per-part DrawPart drawing, both
	# under/over loops with DrawPart.params.set / setRecoil,
	# is a DrawPart subsystem slice later, NOT ported here).
	# `xscl` is `-Mathf.sign(flipSprite)`; arc
	# Mathf.sign(boolean) (Mathf.java:203-205) is 1 if true
	# else -1, so xscl is -1.0 when flip_sprite is true and
	# +1.0 otherwise (`public boolean flipSprite = false;`,
	# Weapon.java:41). `region_drawn` is `region_found`
	# (Weapon.java:253); `cell_drawn` is `cell_region_found`
	# (Weapon.java:255); `heat_drawn` is `heat_region_found`
	# AND `mount_heat > 0` (Weapon.java:261 -- `mount.heat`
	# is a WeaponMount field, WeaponMount.java:22).
	# cellColor / heatColor / applyColor values are
	# render-only, no return key. The trns legs reuse the
	# existing port: no scalar trnsx/trnsy port exists, and
	# `source_angles_trns_vec` (SourceMathState.gd:140)
	# computes exactly Angles.trnsx/trnsy(angle, x, y)
	# (arc Angles.java:74-82, `rv.set(x, y).rotate(angle)`).
	# `mount_recoil` / `mount_rotation` are WeaponMount
	# fields (`public float rotation;` /
	# `public float recoil;`, WeaponMount.java:14/16).
	# `rotate` is the weapon flag (`public boolean rotate =
	# false;`, Weapon.java:45); `base_rotation` is the weapon
	# start rotation (`public float baseRotation = 0f;`,
	# Weapon.java:49); `recoil` is the visual knockback
	# (`public float recoil = 1.5f;`, Weapon.java:81);
	# `recoil_pow` is the recoil power curve (`public float
	# recoilPow = 1.8f;`, Weapon.java:87); `weapon_x` /
	# `weapon_y` are the weapon offsets (`public float x =
	# 5f, y = 0f;`, Weapon.java:93).
	# LIVE CONSEQUENCE: DORMANT live today.
	# draw() is draw code, rendering is outside the game, and
	# no caller reads the new function today -> live behavior
	# does NOT change.
	var z_draw: float = z + layer_offset
	var rotation: float = unit_rotation - 90.0
	var real_recoil: float = pow(mount_recoil, recoil_pow) * recoil
	var weapon_rotation: float = rotation + (mount_rotation if rotate else base_rotation)
	var base_offset: Dictionary = source_math_state.source_angles_trns_vec(rotation, weapon_x, weapon_y)
	var recoil_offset: Dictionary = source_math_state.source_angles_trns_vec(weapon_rotation, 0.0, -real_recoil)
	var wx: float = unit_x + float(base_offset.get("x", 0.0)) + float(recoil_offset.get("x", 0.0))
	var wy: float = unit_y + float(base_offset.get("y", 0.0)) + float(recoil_offset.get("y", 0.0))
	var xscl: float = -1.0 if flip_sprite else 1.0
	var shadow_drawn: bool = shadow > 0.0
	var outline_called: bool = top
	var has_parts: bool = parts_count > 0
	var region_drawn: bool = region_found
	var cell_drawn: bool = cell_region_found
	var heat_drawn: bool = heat_region_found and mount_heat > 0.0
	return {"rotation": rotation, "real_recoil": real_recoil, "weapon_rotation": weapon_rotation, "wx": wx, "wy": wy, "xscl": xscl, "z_draw": z_draw, "shadow_drawn": shadow_drawn, "outline_called": outline_called, "has_parts": has_parts, "region_drawn": region_drawn, "cell_drawn": cell_drawn, "heat_drawn": heat_drawn}

static func source_weapon_range_state(bullet_range: float) -> Dictionary:
	# Weapon.range() (Weapon.java:288-290,
	# `public float range(){` /
	# `return bullet.range;` /
	# `}`). `bullet` is the weapon bullet type
	# (`public BulletType bullet = Bullets.placeholder;`,
	# Weapon.java:33); `bullet.range` is the BulletType range
	# field (`public float range = 0f;`, BulletType.java:161),
	# computed by calculateRange() at init
	# (BulletType.java:854) and afterPatch
	# (BulletType.java:402) -- calculateRange()
	# (BulletType.java:433-439) is already ported
	# (SourceBulletTypeInitRangeState.gd), so this slice takes
	# the catalog `bullet.range` as its one input and returns
	# it unchanged (the N2533 param-driven precedent: dps()
	# took `bullet_estimate_dps` as a float param).
	# LIVE CONSEQUENCE: DORMANT live today.
	# range() is a catalog read, not per-tick, and no caller
	# reads the new function today (UnitType.init range /
	# maxRange, UnitType.java:971-989, and Weapon.update
	# shootLength, Weapon.java:391, are consumer slices
	# later) -> live behavior does NOT change.
	return {"range": bullet_range}

static func source_weapon_update_decay_state(mount_reload: float, mount_recoil: float, mount_recoils: Array, mount_smooth_reload: float, mount_charge: float, mount_charging: bool, mount_shoot: bool, mount_warmup: float, has_continuous_bullet: bool, recoils: int, recoil_time: float, weapon_reload: float, smooth_reload_speed: float, first_shot_delay: float, shoot_warmup_speed: float, linear_warmup: bool, continuous: bool, can: bool, source_delta: float, reload_multiplier: float) -> Dictionary:
	# Weapon.update() leg 1 (Weapon.java:293-306,
	# `boolean can = unit.canShoot();` /
	# `float lastReload = mount.reload;` /
	# `mount.reload = Math.max(mount.reload - Time.delta * unit.reloadMultiplier, 0);` /
	# `mount.recoil = Mathf.approachDelta(mount.recoil, 0, unit.reloadMultiplier / recoilTime);` /
	# `if(recoils > 0){` /
	# `if(mount.recoils == null) mount.recoils = new float[recoils];` /
	# `for(int i = 0; i < recoils; i++){` /
	# `mount.recoils[i] = Mathf.approachDelta(mount.recoils[i], 0, unit.reloadMultiplier / recoilTime);` /
	# `}` /
	# `}` /
	# `mount.smoothReload = Mathf.lerpDelta(mount.smoothReload, mount.reload / reload, smoothReloadSpeed);` /
	# `mount.charge = mount.charging && shoot.firstShotDelay > 0 ? Mathf.approachDelta(mount.charge, 1, 1 / shoot.firstShotDelay) : 0;` /
	# `float warmupTarget = (can && mount.shoot) || (continuous && mount.bullet != null) || mount.charging ? 1f : 0f;` /
	# `if(linearWarmup){` /
	# `mount.warmup = Mathf.approachDelta(mount.warmup, warmupTarget, shootWarmupSpeed);` /
	# `}else{` /
	# `mount.warmup = Mathf.lerpDelta(mount.warmup, warmupTarget, shootWarmupSpeed);` /
	# `}`).
	# `mount_reload` / `mount_recoil` / `mount_recoils` /
	# `mount_smooth_reload` / `mount_charge` /
	# `mount_charging` / `mount_shoot` / `mount_warmup` /
	# `has_continuous_bullet` are WeaponMount fields
	# (`public float reload;` / `public float recoil;` /
	# `public @Nullable float[] recoils;` /
	# `public float smoothReload;` / `public float charge;` /
	# `public boolean charging;` /
	# `public boolean shoot = false;` /
	# `public float warmup;` /
	# `public @Nullable Bullet bullet;`,
	# WeaponMount.java:12/16/18/30/28/26/34/24/47). An empty
	# `mount_recoils` Array is the GDScript representation
	# of Java `mount.recoils == null`.
	# `recoils` is the weapon barrel-recoil count
	# (`public int recoils = -1;`, Weapon.java:83);
	# `recoil_time` is the return time in ticks
	# (`public float recoilTime = -1f;`, Weapon.java:85 --
	# passed through unchanged, NOT clamped or defaulted);
	# `weapon_reload` is the weapon reload in frames
	# (`public float reload = 1;`, Weapon.java:75);
	# `smooth_reload_speed` / `shoot_warmup_speed` are the
	# lerp speeds (`public float shootWarmupSpeed = 0.1f,
	# smoothReloadSpeed = 0.15f;`, Weapon.java:111);
	# `first_shot_delay` is the shoot-pattern delay
	# (`public float firstShotDelay = 0;`,
	# ShootPattern.java:11); `linear_warmup` is the warmup
	# curve flag (`public boolean linearWarmup = false;`,
	# Weapon.java:113); `continuous` is the continuous
	# weapon flag (`public boolean continuous;`,
	# Weapon.java:53). `can` is the `unit.canShoot()`
	# frame bool, taken as an input (canShoot() itself is
	# NOT re-ported here). `source_delta` is `Time.delta`,
	# `reload_multiplier` is `unit.reloadMultiplier`.
	# ORDER TRAP: `smoothReload` lerps toward the UPDATED
	# reload (`reload' / reload`, :302 runs after :294),
	# not the input reload. `lastReload` (:294) is NOT
	# returned by this leg -- the side-flip leg
	# (Weapon.java:427-432) captures the pre-decay reload
	# in a later slice. `charge` else-branch returns
	# exactly 0 (the old charge is NOT kept).
	# LIVE CONSEQUENCE: DORMANT live today.
	# update() has no driver in the port yet, and no caller
	# reads the new function today -> live behavior does
	# NOT change.
	var reload: float = maxf(mount_reload - source_delta * reload_multiplier, 0.0)
	var recoil: float = source_math_state.source_approach_delta(mount_recoil, 0.0, reload_multiplier / recoil_time, source_delta)
	var out_recoils: Array = mount_recoils.duplicate()
	if recoils > 0:
		while out_recoils.size() < recoils:
			out_recoils.append(0.0)
		for i in recoils:
			out_recoils[i] = source_math_state.source_approach_delta(float(out_recoils[i]), 0.0, reload_multiplier / recoil_time, source_delta)
	var smooth_reload: float = source_math_state.source_lerp_delta(mount_smooth_reload, reload / weapon_reload, smooth_reload_speed, source_delta)
	var charge: float = source_math_state.source_approach_delta(mount_charge, 1.0, 1.0 / first_shot_delay, source_delta) if mount_charging and first_shot_delay > 0.0 else 0.0
	var warmup_target: float = 1.0 if (can and mount_shoot) or (continuous and has_continuous_bullet) or mount_charging else 0.0
	var warmup: float = source_math_state.source_approach_delta(mount_warmup, warmup_target, shoot_warmup_speed, source_delta) if linear_warmup else source_math_state.source_lerp_delta(mount_warmup, warmup_target, shoot_warmup_speed, source_delta)
	return {"reload": reload, "recoil": recoil, "recoils": out_recoils, "smooth_reload": smooth_reload, "charge": charge, "warmup": warmup}

static func source_weapon_update_aim_state(unit_x: float, unit_y: float, unit_rotation: float, weapon_x: float, weapon_y: float, weapon_shoot_x: float, weapon_shoot_y: float, mount_rotation: float, mount_target_rotation: float, mount_aim_x: float, mount_aim_y: float, mount_shoot: bool, mount_rotate: bool, can: bool, rotate: bool, rotate_speed: float, rotation_limit: float, base_rotation: float, always_shooting: bool, source_delta: float) -> Dictionary:
	# Weapon.update() leg 2 (Weapon.java:313-315, :350-371,
	# :373, bulletRotation :455-457,
	# `float` /
	# `mountX = unit.x + Angles.trnsx(unit.rotation - 90, x, y),` /
	# `mountY = unit.y + Angles.trnsy(unit.rotation - 90, x, y);` /
	# `if(rotate && (mount.rotate || mount.shoot) && can){` /
	# `float axisX = unit.x + Angles.trnsx(unit.rotation - 90,  x, y),` /
	# `axisY = unit.y + Angles.trnsy(unit.rotation - 90,  x, y);` /
	# `mount.targetRotation = Angles.angle(axisX, axisY, mount.aimX, mount.aimY) - unit.rotation;` /
	# `mount.rotation = Angles.moveToward(mount.rotation, mount.targetRotation, rotateSpeed * Time.delta);` /
	# `if(rotationLimit < 360){` /
	# `float dst = Angles.angleDist(mount.rotation, baseRotation);` /
	# `if(dst > rotationLimit/2f){` /
	# `mount.rotation = Angles.moveToward(mount.rotation, baseRotation, dst - rotationLimit/2f);` /
	# `}` /
	# `}` /
	# `}else if(!rotate){` /
	# `mount.rotation = baseRotation;` /
	# `mount.targetRotation = unit.angleTo(mount.aimX, mount.aimY);` /
	# `}` /
	# `float` /
	# `weaponRotation = unit.rotation - 90 + (rotate ? mount.rotation : baseRotation),` /
	# `bulletX = mountX + Angles.trnsx(weaponRotation, this.shootX, this.shootY),` /
	# `bulletY = mountY + Angles.trnsy(weaponRotation, this.shootX, this.shootY),` /
	# `shootAngle = bulletRotation(unit, mount, bulletX, bulletY);` /
	# `if(alwaysShooting) mount.shoot = true;` /
	# bulletRotation (Weapon.java:455-457,
	# `protected float bulletRotation(Unit unit, WeaponMount mount, float bulletX, float bulletY){` /
	# `return rotate ? unit.rotation + mount.rotation : Angles.angle(bulletX, bulletY, mount.aimX, mount.aimY) + (unit.rotation - unit.angleTo(mount.aimX, mount.aimY)) + baseRotation;` /
	# `}`).
	# `unit_x` / `unit_y` / `unit_rotation` are the unit
	# position and rotation (`unit.x` / `unit.y` /
	# `unit.rotation`). `weapon_x` / `weapon_y` are the
	# weapon offsets (`public float x = 5f, y = 0f;`,
	# Weapon.java:93); `weapon_shoot_x` /
	# `weapon_shoot_y` are the shoot offsets
	# (`public float shootX = 0f, shootY = 3f;`,
	# Weapon.java:91). `mount_rotation` /
	# `mount_target_rotation` / `mount_aim_x` /
	# `mount_aim_y` / `mount_shoot` / `mount_rotate` are
	# WeaponMount fields (`public float rotation;` /
	# `public float targetRotation;` /
	# `public float aimX, aimY;` /
	# `public boolean shoot = false;` /
	# `public boolean rotate = false;`,
	# WeaponMount.java:14/20/32/34/38) -- `mount.shoot` /
	# `mount.rotate` / `mount.aimX` / `mount.aimY` come
	# from the autoTarget block (Weapon.java:315-347) as
	# FRAME INPUTS (the N2540 `can` precedent: that block
	# is BLOCKED on the live entity scan, so its outputs
	# are inputs here, not re-ported). `can` is the
	# `unit.canShoot()` frame bool, taken as an input
	# (canShoot() itself is NOT re-ported here,
	# Weapon.java:293). `rotate` is the weapon flag
	# (`public boolean rotate = false;`, Weapon.java:45);
	# `rotate_speed` is the rotation speed
	# (`public float rotateSpeed = 20f;`, Weapon.java:73);
	# `rotation_limit` is the rotation limit
	# (`public float rotationLimit = 361f;`,
	# Weapon.java:107 -- the 361f default skips the clamp
	# unless it is under 360); `base_rotation` is the
	# weapon start rotation
	# (`public float baseRotation = 0f;`, Weapon.java:49);
	# `always_shooting` is the always-shoot flag
	# (`public boolean alwaysShooting = false;`,
	# Weapon.java:63). `source_delta` is `Time.delta`.
	# ORDER TRAP: `axisX` / `axisY` (:351-352) are the
	# IDENTICAL formula to `mountX` / `mountY` (:314-315)
	# -- the same value, recomputed, not a different
	# offset. The rotate block reads `mount.rotate` /
	# `mount.shoot` BEFORE alwaysShooting (:373) sets
	# `mount.shoot = true` -- the returned `mount_shoot`
	# is the post-alwaysShooting value, but the rotate
	# guard uses the input. `mount.rotation` used in
	# weaponRotation (:368) and bulletRotation (:456) is
	# the UPDATED rotation, not the input. The `!rotate`
	# branch sets `mount.targetRotation =
	# unit.angleTo(aimX, aimY)` with NO subtraction of
	# `unit.rotation` (unlike the rotate branch).
	# `rotationLimit` default 361f skips the clamp unless
	# it is under 360, and `dst` is computed on the
	# moveToward-updated rotation. bulletRotation's
	# non-rotate branch is all three terms:
	# `Angles.angle(bulletX, bulletY, aimX, aimY) +
	# (unit.rotation - unit.angleTo(aimX, aimY)) +
	# baseRotation` (`unit.angleTo(x, y)` is
	# `Angles.angle(unit.x, unit.y, x, y)` -- the same
	# `source_angles_angle` helper in the port).
	# LIVE CONSEQUENCE: DORMANT live today.
	# update() has no driver in the port yet, and no caller
	# reads the new function today -> live behavior does
	# NOT change.
	var mount_offset: Dictionary = source_math_state.source_angles_trns_vec(unit_rotation - 90.0, weapon_x, weapon_y)
	var mount_x: float = unit_x + float(mount_offset.get("x", 0.0))
	var mount_y: float = unit_y + float(mount_offset.get("y", 0.0))
	var out_rotation: float = mount_rotation
	var out_target_rotation: float = mount_target_rotation
	if rotate and (mount_rotate or mount_shoot) and can:
		var axis_offset: Dictionary = source_math_state.source_angles_trns_vec(unit_rotation - 90.0, weapon_x, weapon_y)
		var axis_x: float = unit_x + float(axis_offset.get("x", 0.0))
		var axis_y: float = unit_y + float(axis_offset.get("y", 0.0))
		out_target_rotation = source_math_state.source_angles_angle(axis_x, axis_y, mount_aim_x, mount_aim_y) - unit_rotation
		out_rotation = source_math_state.source_angles_move_toward(mount_rotation, out_target_rotation, rotate_speed * source_delta)
		if rotation_limit < 360.0:
			var dst: float = source_math_state.source_angles_angle_dist(out_rotation, base_rotation)
			if dst > rotation_limit / 2.0:
				out_rotation = source_math_state.source_angles_move_toward(out_rotation, base_rotation, dst - rotation_limit / 2.0)
	elif not rotate:
		out_rotation = base_rotation
		out_target_rotation = source_math_state.source_angles_angle(unit_x, unit_y, mount_aim_x, mount_aim_y)
	var weapon_rotation: float = unit_rotation - 90.0 + (out_rotation if rotate else base_rotation)
	var bullet_offset: Dictionary = source_math_state.source_angles_trns_vec(weapon_rotation, weapon_shoot_x, weapon_shoot_y)
	var bullet_x: float = mount_x + float(bullet_offset.get("x", 0.0))
	var bullet_y: float = mount_y + float(bullet_offset.get("y", 0.0))
	var shoot_angle: float = (unit_rotation + out_rotation) if rotate else source_math_state.source_angles_angle(bullet_x, bullet_y, mount_aim_x, mount_aim_y) + (unit_rotation - source_math_state.source_angles_angle(unit_x, unit_y, mount_aim_x, mount_aim_y)) + base_rotation
	var out_shoot: bool = true if always_shooting else mount_shoot
	return {"mount_x": mount_x, "mount_y": mount_y, "mount_rotation": out_rotation, "mount_target_rotation": out_target_rotation, "weapon_rotation": weapon_rotation, "bullet_x": bullet_x, "bullet_y": bullet_y, "shoot_angle": shoot_angle, "mount_shoot": out_shoot}

# Weapon.findTarget (N2916, Weapon.java:447-449):
# delegate descriptor; effective range adds the
# absolute shootY, the unit predicate forwards both
# flags, and the tile predicate short-circuits on
# ground and on targetUnderBlocks, pinned by the
# read flags. A null unit throws on its team read
# before the callee call is recorded.
static func source_weapon_find_target_state(unit_null: bool, unit_team: Variant, x: float, y: float, target_range: float, shoot_y: float, air: bool, ground: bool, target_under_blocks: Variant, candidate_block_under_bullets: Variant, candidate_unit_check_target: Variant, closest_target_result: Variant) -> Dictionary:
	var effective_range: float = PackedFloat32Array([target_range + abs(shoot_y)])[0]
	if unit_null:
		return {"ops": [], "effective_range": effective_range, "unit_predicate_air": air, "unit_predicate_ground": ground, "candidate_unit_predicate_result": candidate_unit_check_target, "tile_predicate_result": null, "tile_type_read": false, "tile_block_read": false, "result": null, "thrown_error": "NullPointerException", "thrown_stage": "unit_team"}
	var ops: Array = [["closest_target", unit_team, x, y, effective_range]]
	var tile_result: Variant = false
	var type_read := false
	var block_read := false
	if ground:
		type_read = true
		if target_under_blocks == null:
			return {"ops": ops, "effective_range": effective_range, "unit_predicate_air": air, "unit_predicate_ground": ground, "candidate_unit_predicate_result": candidate_unit_check_target, "tile_predicate_result": null, "tile_type_read": type_read, "tile_block_read": block_read, "result": null, "thrown_error": "NullPointerException", "thrown_stage": "tile_predicate_target_under_blocks"}
		if target_under_blocks == true:
			tile_result = true
		else:
			block_read = true
			if candidate_block_under_bullets == null:
				return {"ops": ops, "effective_range": effective_range, "unit_predicate_air": air, "unit_predicate_ground": ground, "candidate_unit_predicate_result": candidate_unit_check_target, "tile_predicate_result": null, "tile_type_read": type_read, "tile_block_read": block_read, "result": null, "thrown_error": "NullPointerException", "thrown_stage": "tile_predicate_block"}
			tile_result = candidate_block_under_bullets != true
	return {"ops": ops, "effective_range": effective_range, "unit_predicate_air": air, "unit_predicate_ground": ground, "candidate_unit_predicate_result": candidate_unit_check_target, "tile_predicate_result": tile_result, "tile_type_read": type_read, "tile_block_read": block_read, "result": closest_target_result, "thrown_error": null, "thrown_stage": null}

# Weapon.checkTarget (N2916, Weapon.java:451-453):
# delegate descriptor; true from the callee means
# the target is invalid, the target forwards with
# no guard, and the effective range matches the
# findTarget formula.
static func source_weapon_check_target_state(unit_null: bool, unit_team: Variant, target: Variant, x: float, y: float, target_range: float, shoot_y: float, invalidate_target_result: Variant) -> Dictionary:
	var effective_range: float = PackedFloat32Array([target_range + abs(shoot_y)])[0]
	if unit_null:
		return {"ops": [], "effective_range": effective_range, "target_forwarded": target, "result": null, "thrown_error": "NullPointerException", "thrown_stage": "unit_team"}
	return {"ops": [["invalidate_target", target, unit_team, x, y, effective_range]], "effective_range": effective_range, "target_forwarded": target, "result": invalidate_target_result, "thrown_error": null, "thrown_stage": null}

# Weapon.bulletRotation (N2916 twin-register,
# Weapon.java:455-457; declaration and body owned
# by N838/N862, body also N2541): the rotate leg
# adds unit and mount rotation only, the fixed leg
# adds the bullet-to-aim angle, the unit rotation
# offset from its aim angle, and baseRotation, with
# no normalization and left-to-right null order.
static func source_weapon_bullet_rotation_state(rotate: bool, unit_null: bool, unit_rotation: float, unit_x: float, unit_y: float, mount_null: bool, mount_rotation: float, mount_aim_x: float, mount_aim_y: float, bullet_x: float, bullet_y: float, base_rotation: float) -> Dictionary:
	if rotate:
		if unit_null:
			return {"bullet_rotation": null, "angle_bullet_to_aim": null, "angle_unit_to_aim": null, "base_rotation_added": false, "bullet_position_read": false, "aim_read": false, "thrown_error": "NullPointerException", "thrown_stage": "unit_rotation"}
		if mount_null:
			return {"bullet_rotation": null, "angle_bullet_to_aim": null, "angle_unit_to_aim": null, "base_rotation_added": false, "bullet_position_read": false, "aim_read": false, "thrown_error": "NullPointerException", "thrown_stage": "mount_rotation"}
		return {"bullet_rotation": PackedFloat32Array([unit_rotation + mount_rotation])[0], "angle_bullet_to_aim": null, "angle_unit_to_aim": null, "base_rotation_added": false, "bullet_position_read": false, "aim_read": false, "thrown_error": null, "thrown_stage": null}
	if mount_null:
		return {"bullet_rotation": null, "angle_bullet_to_aim": null, "angle_unit_to_aim": null, "base_rotation_added": true, "bullet_position_read": true, "aim_read": true, "thrown_error": "NullPointerException", "thrown_stage": "mount_aim_x"}
	var angle_bullet: float = source_math_state.source_angles_angle(bullet_x, bullet_y, mount_aim_x, mount_aim_y)
	if unit_null:
		return {"bullet_rotation": null, "angle_bullet_to_aim": angle_bullet, "angle_unit_to_aim": null, "base_rotation_added": true, "bullet_position_read": true, "aim_read": true, "thrown_error": "NullPointerException", "thrown_stage": "unit_rotation"}
	var angle_unit: float = source_math_state.source_angles_angle(unit_x, unit_y, mount_aim_x, mount_aim_y)
	var rotation: float = PackedFloat32Array([angle_bullet + (unit_rotation - angle_unit) + base_rotation])[0]
	return {"bullet_rotation": rotation, "angle_bullet_to_aim": angle_bullet, "angle_unit_to_aim": angle_unit, "base_rotation_added": true, "bullet_position_read": true, "aim_read": true, "thrown_error": null, "thrown_stage": null}

# Weapon cooldownTime field default (Weapon.java:89, `public float cooldownTime = 20f;`):
# field-decl-only slice (merge decision: remote N2542 trimmed to this one expr -- the
# heat-decay leg it carried is owned by N864, SourceWeaponBulletContinuousState.gd:231,
# which reads cooldownTime from the weapon state with this same default). The default
# is also the live const SourceWeaponDefaults.COOLDOWN_TIME_DEFAULT (20.0); this func
# is the slice's live home for the decl, per the N2440 field-decl precedent. NO driver
# tick line: a def field default, not per-tick state.
static func source_weapon_cooldown_time_defaults_state() -> Dictionary:
	return {"cooldown_time": 20.0}

# Weapon side-flip field defaults (Weapon.java:125/:43/:41, WeaponMount.java:40):
# field-decl-only slice (merge decision: remote N2543 trimmed -- the
# side-flip leg it carried is owned by local N856 (flip body,
# `wasFlipped` / if / 2 assignments) + N870 (`lastReload`); the
# `public float reload = 1;` expr is already claimed by N2534 +
# N2535 and NOT taken here). The 4 decls kept here, per the N2440
# field-decl precedent + the N2542 trim precedent:
# `//flip weapon shoot side for alternating weapons`
# `public int otherSide = -1;` / `public boolean alternate = true;` /
# `public boolean flipSprite = false;` / `public boolean side;`
# (WeaponMount, Java boolean default false). NO driver tick line: def
# field defaults, not per-tick state.
static func source_weapon_side_flip_defaults_state() -> Dictionary:
	return {"other_side": -1, "alternate": true, "flip_sprite": false, "side": false}

# Weapon.flip (N2917, Weapon.java:544-551): the
# four field assignments land before the pattern is
# copied, and the copy is assigned before it flips,
# so the original pattern is never flipped and a
# throw keeps whichever assignment already ran.
static func source_weapon_flip_state(x: float, shoot_x: float, base_rotation: float, flip_sprite: bool, shoot: Variant, shoot_copy_result: Variant, shoot_copy_throws: bool, shoot_flip_throws: bool) -> Dictionary:
	var out_x: float = PackedFloat32Array([-x])[0]
	var out_shoot_x: float = PackedFloat32Array([-shoot_x])[0]
	var out_base_rotation: float = PackedFloat32Array([-base_rotation])[0]
	var out_flip_sprite := not flip_sprite
	if shoot == null:
		return {"ops": [], "x": out_x, "shoot_x": out_shoot_x, "base_rotation": out_base_rotation, "flip_sprite": out_flip_sprite, "shoot": null, "original_shoot_flipped": false, "thrown_error": "NullPointerException", "thrown_stage": "shoot_copy"}
	var ops: Array = [["shoot_copy", shoot]]
	if shoot_copy_throws:
		return {"ops": ops, "x": out_x, "shoot_x": out_shoot_x, "base_rotation": out_base_rotation, "flip_sprite": out_flip_sprite, "shoot": shoot, "original_shoot_flipped": false, "thrown_error": "RuntimeException", "thrown_stage": "shoot_copy"}
	ops.append(["shoot_flip", shoot_copy_result])
	if shoot_flip_throws:
		return {"ops": ops, "x": out_x, "shoot_x": out_shoot_x, "base_rotation": out_base_rotation, "flip_sprite": out_flip_sprite, "shoot": shoot_copy_result, "original_shoot_flipped": shoot_copy_result == shoot, "thrown_error": "RuntimeException", "thrown_stage": "shoot_flip"}
	return {"ops": ops, "x": out_x, "shoot_x": out_shoot_x, "base_rotation": out_base_rotation, "flip_sprite": out_flip_sprite, "shoot": shoot_copy_result, "original_shoot_flipped": shoot_copy_result == shoot, "thrown_error": null, "thrown_stage": null}

# Weapon.copy (N2917, Weapon.java:553-559): a
# shallow clone; only CloneNotSupportedException is
# wrapped, with its cause kept, and any other throw
# propagates verbatim.
static func source_weapon_copy_state(weapon: Variant, clone_result: Variant, clone_throws_clone_not_supported: bool, clone_throws_other: Variant) -> Dictionary:
	if clone_throws_clone_not_supported:
		return {"result": null, "shallow_shared_fields": [], "thrown_error": "RuntimeException", "thrown_message": "very good language design", "thrown_cause": "CloneNotSupportedException", "thrown_stage": "clone"}
	if clone_throws_other != null:
		return {"result": null, "shallow_shared_fields": [], "thrown_error": clone_throws_other, "thrown_message": null, "thrown_cause": null, "thrown_stage": "clone"}
	return {"result": clone_result, "shallow_shared_fields": ["bullet", "shoot", "parts"], "thrown_error": null, "thrown_message": null, "thrown_cause": null, "thrown_stage": null}

static func source_weapon_init_state(always_continuous: bool, continuous: bool) -> Dictionary:
	# Weapon.init() (Weapon.java:561-566,
	# `@CallSuper` /
	# `public void init(){` /
	# `if(alwaysContinuous){` /
	# `continuous = true;` /
	# `}`).
	# `always_continuous` is the always-continuous flag
	# (`/** whether this weapon uses continuous fire
	# without reloading; implies continuous = true */
	# public boolean alwaysContinuous;`, Weapon.java:55).
	# `continuous` is the current hold-bullet flag (`/**
	# whether to hold the bullet in place while firing; it
	# will still require reload. */ public boolean
	# continuous;`, Weapon.java:53) -- a separate param
	# because the pure function returns the field's new
	# value without mutating live state (the N2540
	# precedent: a count / null-check is an input).
	# Only set when `alwaysContinuous` is true; otherwise
	# the current `continuous` value is kept unchanged
	# (including when it is already true).
	# LIVE CONSEQUENCE: DORMANT live today.
	# init() has no driver in the port yet, and no caller
	# reads the new function today -> live behavior does
	# NOT change.
	var out_continuous: bool = true if always_continuous else continuous
	return {"continuous": out_continuous}

# Weapon.load (N2917, Weapon.java:568-578): four
# atlas finds in order, each region assigned as its
# find returns, then every part has its shading
# cleared before it loads with the raw name. A null
# name stringifies for the finds but forwards raw
# to the parts.
static func source_weapon_load_state(name: Variant, atlas_find_results: Array, atlas_find_throw_index: int, current_region: Variant, current_heat_region: Variant, current_cell_region: Variant, current_outline_region: Variant, parts: Array, part_load_throw_index: int) -> Dictionary:
	var name_str: String = "null" if name == null else str(name)
	var find_names: Array = [name_str, name_str + "-heat", name_str + "-cell", name_str + "-outline"]
	var regions: Array = [current_region, current_heat_region, current_cell_region, current_outline_region]
	var parts_state: Array = []
	for part in parts:
		parts_state.append({"part": part, "turret_shading": null, "status": "untouched"})
	var ops: Array = []
	for i in 4:
		ops.append(["atlas_find", find_names[i]])
		if i == atlas_find_throw_index:
			return {"ops": ops, "region": regions[0], "heat_region": regions[1], "cell_region": regions[2], "outline_region": regions[3], "parts_state": parts_state, "thrown_error": "RuntimeException", "thrown_stage": "atlas_find", "thrown_index": i}
		regions[i] = atlas_find_results[i] if i < atlas_find_results.size() else null
	for i in parts.size():
		if parts[i] == null:
			return {"ops": ops, "region": regions[0], "heat_region": regions[1], "cell_region": regions[2], "outline_region": regions[3], "parts_state": parts_state, "thrown_error": "NullPointerException", "thrown_stage": "part_turret_shading", "thrown_index": i}
		parts_state[i] = {"part": parts[i], "turret_shading": false, "status": "shading_cleared"}
		ops.append(["part_load", parts[i], name])
		if i == part_load_throw_index:
			return {"ops": ops, "region": regions[0], "heat_region": regions[1], "cell_region": regions[2], "outline_region": regions[3], "parts_state": parts_state, "thrown_error": "RuntimeException", "thrown_stage": "part_load", "thrown_index": i}
		parts_state[i] = {"part": parts[i], "turret_shading": false, "status": "loaded"}
	return {"ops": ops, "region": regions[0], "heat_region": regions[1], "cell_region": regions[2], "outline_region": regions[3], "parts_state": parts_state, "thrown_error": null, "thrown_stage": null, "thrown_index": null}

# Weapon.toString (N2917, Weapon.java:581-583):
# a null or empty name is the bare class name, any
# other name, whitespace included, is kept verbatim.
static func source_weapon_to_string_state(name: Variant) -> Dictionary:
	var name_null: bool = name == null
	var name_empty: bool = not name_null and str(name).is_empty()
	return {"result": "Weapon" if name_null or name_empty else "Weapon: " + str(name), "name_null": name_null, "name_empty": name_empty}

# PointDefenseBulletWeapon.findTarget (N2918,
# PointDefenseBulletWeapon.java:27-29): descriptor;
# intersect callee-result list, arc Seq.min filter
# and score evaluated here, later bullet wins ties,
# air/ground ignored, range verbatim, unit team
# read inside the filter.
static func source_point_defense_bullet_weapon_find_target_state(unit_null: bool, unit_team: Variant, x: float, y: float, target_range: float, air: bool, ground: bool, damage_target_weight: float, bullets: Array) -> Dictionary:
	var box: Array = [PackedFloat32Array([x - target_range])[0], PackedFloat32Array([y - target_range])[0], PackedFloat32Array([target_range * 2.0])[0], PackedFloat32Array([target_range * 2.0])[0]]
	var ops: Array = [["intersect", box[0], box[1], box[2], box[3]]]
	var passed: Array = []
	var scores: Array = []
	var result: Variant = null
	var result_score: Variant = null
	var min_score: float = PackedFloat32Array([3.4028234663852886e38])[0]
	var evaluated := 0
	for i in bullets.size():
		var b: Variant = bullets[i]
		evaluated += 1
		if b == null:
			return {"ops": ops, "intersect_box": box, "evaluated": evaluated, "passed_tokens": passed, "scores": scores, "result": null, "result_score": null, "thrown_error": "NullPointerException", "thrown_stage": "filter_bullet_team", "thrown_index": i}
		if unit_null:
			return {"ops": ops, "intersect_box": box, "evaluated": evaluated, "passed_tokens": passed, "scores": scores, "result": null, "result_score": null, "thrown_error": "NullPointerException", "thrown_stage": "filter_unit_team", "thrown_index": i}
		if b.get("team") == unit_team:
			continue
		if b.get("hittable") == null:
			return {"ops": ops, "intersect_box": box, "evaluated": evaluated, "passed_tokens": passed, "scores": scores, "result": null, "result_score": null, "thrown_error": "NullPointerException", "thrown_stage": "filter_hittable", "thrown_index": i}
		if b.get("hittable") != true:
			continue
		if b.get("collides_air") == true and b.get("collides_tiles") != true:
			continue
		var dx: float = PackedFloat32Array([float(b.get("x")) - x])[0]
		var dy: float = PackedFloat32Array([float(b.get("y")) - y])[0]
		var dst2: float = PackedFloat32Array([PackedFloat32Array([dx * dx])[0] + PackedFloat32Array([dy * dy])[0]])[0]
		var score: float = PackedFloat32Array([dst2 - PackedFloat32Array([float(b.get("damage")) * damage_target_weight])[0]])[0]
		passed.append(b.get("token"))
		scores.append(score)
		if score <= min_score:
			min_score = score
			result = b.get("token")
			result_score = score
	return {"ops": ops, "intersect_box": box, "evaluated": evaluated, "passed_tokens": passed, "scores": scores, "result": result, "result_score": result_score, "thrown_error": null, "thrown_stage": null, "thrown_index": null}

# PointDefenseBulletWeapon.checkTarget (N2918,
# PointDefenseBulletWeapon.java:32-34): descriptor;
# negated validity, true means invalid, within read
# first, x/y unused, range verbatim.
static func source_point_defense_bullet_weapon_check_target_state(unit_null: bool, unit_team: Variant, target: Variant, x: float, y: float, target_range: float) -> Dictionary:
	if target == null:
		return {"ops": [], "within_result": null, "team_read": false, "type_read": false, "hittable_read": false, "valid": null, "result": null, "thrown_error": "NullPointerException", "thrown_stage": "target_within"}
	var ops: Array = [["within", target.get("token"), target_range]]
	if unit_null:
		return {"ops": ops, "within_result": null, "team_read": false, "type_read": false, "hittable_read": false, "valid": null, "result": null, "thrown_error": "NullPointerException", "thrown_stage": "within_unit"}
	var within: bool = target.get("within") == true
	if not within:
		return {"ops": ops, "within_result": false, "team_read": false, "type_read": false, "hittable_read": false, "valid": false, "result": true, "thrown_error": null, "thrown_stage": null}
	if target.get("team") == unit_team:
		return {"ops": ops, "within_result": true, "team_read": true, "type_read": false, "hittable_read": false, "valid": false, "result": true, "thrown_error": null, "thrown_stage": null}
	if target.get("is_bullet") != true:
		return {"ops": ops, "within_result": true, "team_read": true, "type_read": false, "hittable_read": false, "valid": false, "result": true, "thrown_error": null, "thrown_stage": null}
	if target.get("type_null") == true:
		return {"ops": ops, "within_result": true, "team_read": true, "type_read": true, "hittable_read": false, "valid": false, "result": true, "thrown_error": null, "thrown_stage": null}
	var valid: bool = target.get("hittable") == true
	return {"ops": ops, "within_result": true, "team_read": true, "type_read": true, "hittable_read": true, "valid": valid, "result": not valid, "thrown_error": null, "thrown_stage": null}

# PointDefenseBulletWeapon.handleBullet (N2918,
# PointDefenseBulletWeapon.java:37-43): descriptor;
# super first, data assigned only for a bullet
# target, old data kept otherwise.
static func source_point_defense_bullet_weapon_handle_bullet_state(unit: Variant, mount: Variant, mount_null: bool, mount_target: Variant, bullet: Variant, bullet_null: bool, bullet_data: Variant, super_throws: bool) -> Dictionary:
	var ops: Array = [["super_handle_bullet", unit, mount, bullet]]
	if super_throws:
		return {"ops": ops, "assigned": false, "data_result": bullet_data, "thrown_error": "SuperThrow", "thrown_stage": "super_handle_bullet"}
	if mount_null:
		return {"ops": ops, "assigned": false, "data_result": bullet_data, "thrown_error": "NullPointerException", "thrown_stage": "mount_target"}
	if mount_target != null and mount_target.get("is_bullet") == true:
		if bullet_null:
			return {"ops": ops, "assigned": false, "data_result": bullet_data, "thrown_error": "NullPointerException", "thrown_stage": "bullet_data"}
		return {"ops": ops, "assigned": true, "data_result": mount_target.get("token"), "thrown_error": null, "thrown_stage": null}
	return {"ops": ops, "assigned": false, "data_result": bullet_data, "thrown_error": null, "thrown_stage": null}

# PointDefenseWeapon.addStats (N2918,
# PointDefenseWeapon.java:43-46): presentation
# descriptor; bundle text added with no row before
# it, then super addStats.
static func source_point_defense_weapon_add_stats_state(unit_type: Variant, table_null: bool, bundle_format_result: Variant, add_throws: bool, super_throws: bool) -> Dictionary:
	if table_null:
		return {"ops": [], "added_text": null, "super_called": false, "thrown_error": "NullPointerException", "thrown_stage": "table_add"}
	var ops: Array = [["add", bundle_format_result]]
	if add_throws:
		return {"ops": ops, "added_text": bundle_format_result, "super_called": false, "thrown_error": "AddThrow", "thrown_stage": "table_add"}
	ops.append(["super_add_stats", unit_type])
	if super_throws:
		return {"ops": ops, "added_text": bundle_format_result, "super_called": true, "thrown_error": "SuperThrow", "thrown_stage": "super_add_stats"}
	return {"ops": ops, "added_text": bundle_format_result, "super_called": true, "thrown_error": null, "thrown_stage": null}

# PointDefenseWeapon.findTarget (N2918,
# PointDefenseWeapon.java:49-51): descriptor;
# filter is enemy team and hittable only, score is
# pure dst2, later bullet wins ties.
static func source_point_defense_weapon_find_target_state(unit_null: bool, unit_team: Variant, x: float, y: float, target_range: float, air: bool, ground: bool, bullets: Array) -> Dictionary:
	var box: Array = [PackedFloat32Array([x - target_range])[0], PackedFloat32Array([y - target_range])[0], PackedFloat32Array([target_range * 2.0])[0], PackedFloat32Array([target_range * 2.0])[0]]
	var ops: Array = [["intersect", box[0], box[1], box[2], box[3]]]
	var passed: Array = []
	var scores: Array = []
	var result: Variant = null
	var result_score: Variant = null
	var min_score: float = PackedFloat32Array([3.4028234663852886e38])[0]
	var evaluated := 0
	for i in bullets.size():
		var b: Variant = bullets[i]
		evaluated += 1
		if b == null:
			return {"ops": ops, "intersect_box": box, "evaluated": evaluated, "passed_tokens": passed, "scores": scores, "result": null, "result_score": null, "thrown_error": "NullPointerException", "thrown_stage": "filter_bullet_team", "thrown_index": i}
		if unit_null:
			return {"ops": ops, "intersect_box": box, "evaluated": evaluated, "passed_tokens": passed, "scores": scores, "result": null, "result_score": null, "thrown_error": "NullPointerException", "thrown_stage": "filter_unit_team", "thrown_index": i}
		if b.get("team") == unit_team:
			continue
		if b.get("hittable") == null:
			return {"ops": ops, "intersect_box": box, "evaluated": evaluated, "passed_tokens": passed, "scores": scores, "result": null, "result_score": null, "thrown_error": "NullPointerException", "thrown_stage": "filter_hittable", "thrown_index": i}
		if b.get("hittable") != true:
			continue
		var dx: float = PackedFloat32Array([float(b.get("x")) - x])[0]
		var dy: float = PackedFloat32Array([float(b.get("y")) - y])[0]
		var score: float = PackedFloat32Array([PackedFloat32Array([dx * dx])[0] + PackedFloat32Array([dy * dy])[0]])[0]
		passed.append(b.get("token"))
		scores.append(score)
		if score <= min_score:
			min_score = score
			result = b.get("token")
			result_score = score
	return {"ops": ops, "intersect_box": box, "evaluated": evaluated, "passed_tokens": passed, "scores": scores, "result": result, "result_score": result_score, "thrown_error": null, "thrown_stage": null, "thrown_index": null}

# PointDefenseWeapon.checkTarget (N2918,
# PointDefenseWeapon.java:54-56): descriptor;
# negated validity, true means invalid, within read
# first, x/y unused, range verbatim.
static func source_point_defense_weapon_check_target_state(unit_null: bool, unit_team: Variant, target: Variant, x: float, y: float, target_range: float) -> Dictionary:
	if target == null:
		return {"ops": [], "within_result": null, "team_read": false, "type_read": false, "hittable_read": false, "valid": null, "result": null, "thrown_error": "NullPointerException", "thrown_stage": "target_within"}
	var ops: Array = [["within", target.get("token"), target_range]]
	if unit_null:
		return {"ops": ops, "within_result": null, "team_read": false, "type_read": false, "hittable_read": false, "valid": null, "result": null, "thrown_error": "NullPointerException", "thrown_stage": "within_unit"}
	var within: bool = target.get("within") == true
	if not within:
		return {"ops": ops, "within_result": false, "team_read": false, "type_read": false, "hittable_read": false, "valid": false, "result": true, "thrown_error": null, "thrown_stage": null}
	if target.get("team") == unit_team:
		return {"ops": ops, "within_result": true, "team_read": true, "type_read": false, "hittable_read": false, "valid": false, "result": true, "thrown_error": null, "thrown_stage": null}
	if target.get("is_bullet") != true:
		return {"ops": ops, "within_result": true, "team_read": true, "type_read": false, "hittable_read": false, "valid": false, "result": true, "thrown_error": null, "thrown_stage": null}
	if target.get("type_null") == true:
		return {"ops": ops, "within_result": true, "team_read": true, "type_read": true, "hittable_read": false, "valid": false, "result": true, "thrown_error": null, "thrown_stage": null}
	var valid: bool = target.get("hittable") == true
	return {"ops": ops, "within_result": true, "team_read": true, "type_read": true, "hittable_read": true, "valid": valid, "result": not valid, "thrown_error": null, "thrown_stage": null}

# PointDefenseWeapon.shoot (N2920,
# PointDefenseWeapon.java:59-76): descriptor;
# non bullet target returns at once, bullet damage
# multiplies left to right in float32, strictly
# greater target damage is set down else the target
# is removed, then four effects in order and the
# recoil and heat hard assign last.
static func source_point_defense_weapon_shoot_state(mount_null: bool, mount_target: Variant, bullet_null: bool, bullet_damage: float, unit_null: bool, unit_damage_multiplier: float, unit_team: Variant, unit_damage_result: float, color: Variant, shoot_x: float, shoot_y: float, rotation: float, random_result: float, beam_effect_null: bool, shoot_effect_null: bool, hit_effect_null: bool, shoot_sound_null: bool, beam_effect_throws: bool, shoot_effect_throws: bool, hit_effect_throws: bool, shoot_sound_throws: bool, mount_recoil: float, mount_heat: float) -> Dictionary:
	if mount_null:
		return {"ops": [], "bullet_damage": null, "target_damage_after": null, "target_removed": false, "damage_reads": 0, "mount_recoil": mount_recoil, "mount_heat": mount_heat, "thrown_error": "NullPointerException", "thrown_stage": "mount_target"}
	if mount_target == null or mount_target.get("is_bullet") != true:
		return {"ops": [], "bullet_damage": null, "target_damage_after": null, "target_removed": false, "damage_reads": 0, "mount_recoil": mount_recoil, "mount_heat": mount_heat, "thrown_error": null, "thrown_stage": null}
	if bullet_null:
		return {"ops": [], "bullet_damage": null, "target_damage_after": null, "target_removed": false, "damage_reads": 0, "mount_recoil": mount_recoil, "mount_heat": mount_heat, "thrown_error": "NullPointerException", "thrown_stage": "bullet_damage"}
	if unit_null:
		return {"ops": [], "bullet_damage": null, "target_damage_after": null, "target_removed": false, "damage_reads": 0, "mount_recoil": mount_recoil, "mount_heat": mount_heat, "thrown_error": "NullPointerException", "thrown_stage": "unit_damage_multiplier"}
	var computed_damage: float = PackedFloat32Array([PackedFloat32Array([bullet_damage * unit_damage_multiplier])[0] * unit_damage_result])[0]
	var ops: Array = []
	var target_damage_after: Variant = null
	var target_removed := false
	var damage_reads := 1
	if float(mount_target.get("damage")) > computed_damage:
		damage_reads = 2
		var second_read: float = float(mount_target.get("damage")) if mount_target.get("damage_second") == null else float(mount_target.get("damage_second"))
		target_damage_after = PackedFloat32Array([second_read - computed_damage])[0]
		ops.append(["target_damage", mount_target.get("token"), target_damage_after])
	else:
		target_removed = true
		ops.append(["target_remove", mount_target.get("token")])
	ops.append(["beam_effect_at", shoot_x, shoot_y, rotation, color, mount_target.get("token"), float(mount_target.get("x")), float(mount_target.get("y"))])
	if beam_effect_null or beam_effect_throws:
		return {"ops": ops, "bullet_damage": computed_damage, "target_damage_after": target_damage_after, "target_removed": target_removed, "damage_reads": damage_reads, "mount_recoil": mount_recoil, "mount_heat": mount_heat, "thrown_error": "NullPointerException" if beam_effect_null else "BeamEffectThrow", "thrown_stage": "beam_effect_at"}
	ops.append(["shoot_effect_at", shoot_x, shoot_y, rotation, color])
	if shoot_effect_null or shoot_effect_throws:
		return {"ops": ops, "bullet_damage": computed_damage, "target_damage_after": target_damage_after, "target_removed": target_removed, "damage_reads": damage_reads, "mount_recoil": mount_recoil, "mount_heat": mount_heat, "thrown_error": "NullPointerException" if shoot_effect_null else "ShootEffectThrow", "thrown_stage": "shoot_effect_at"}
	ops.append(["hit_effect_at", float(mount_target.get("x")), float(mount_target.get("y")), color])
	if hit_effect_null or hit_effect_throws:
		return {"ops": ops, "bullet_damage": computed_damage, "target_damage_after": target_damage_after, "target_removed": target_removed, "damage_reads": damage_reads, "mount_recoil": mount_recoil, "mount_heat": mount_heat, "thrown_error": "NullPointerException" if hit_effect_null else "HitEffectThrow", "thrown_stage": "hit_effect_at"}
	ops.append(["shoot_sound_at", shoot_x, shoot_y, random_result])
	if shoot_sound_null or shoot_sound_throws:
		return {"ops": ops, "bullet_damage": computed_damage, "target_damage_after": target_damage_after, "target_removed": target_removed, "damage_reads": damage_reads, "mount_recoil": mount_recoil, "mount_heat": mount_heat, "thrown_error": "NullPointerException" if shoot_sound_null else "ShootSoundThrow", "thrown_stage": "shoot_sound_at"}
	return {"ops": ops, "bullet_damage": computed_damage, "target_damage_after": target_damage_after, "target_removed": target_removed, "damage_reads": damage_reads, "mount_recoil": 1.0, "mount_heat": 1.0, "thrown_error": null, "thrown_stage": null}

# RepairBeamWeapon.addStats (N2919,
# RepairBeamWeapon.java:67-70): presentation
# descriptor; one row plus the repair speed text,
# super addStats is never called, the unit type
# argument is never read.
static func source_repair_beam_weapon_add_stats_state(unit_type: Variant, table_null: bool, mirror: bool, repair_speed: float, stat_repair_speed_localized: Variant, stat_per_second_localized: Variant, add_throws: bool) -> Dictionary:
	if table_null:
		return {"ops": [], "added_text": null, "repair_speed_int": null, "super_called": false, "thrown_error": "NullPointerException", "thrown_stage": "table_row"}
	var repair_speed_int: int = _weapon_java_int_cast(PackedFloat32Array([repair_speed * 60.0])[0])
	var text: String = "[lightgray]" + ("null" if stat_repair_speed_localized == null else str(stat_repair_speed_localized)) + ": " + ("2x " if mirror else "") + "[white]" + str(repair_speed_int) + " " + ("null" if stat_per_second_localized == null else str(stat_per_second_localized))
	var ops: Array = [["row"], ["add", text]]
	if add_throws:
		return {"ops": ops, "added_text": text, "repair_speed_int": repair_speed_int, "super_called": false, "thrown_error": "AddThrow", "thrown_stage": "table_add"}
	return {"ops": ops, "added_text": text, "repair_speed_int": repair_speed_int, "super_called": false, "thrown_error": null, "thrown_stage": null}

# RepairBeamWeapon.load (N2919,
# RepairBeamWeapon.java:78-85): descriptor; super
# load first, then four fixed atlas names assigned
# in order, never derived from the weapon name.
static func source_repair_beam_weapon_load_state(super_throws: bool, atlas_find_results: Array, atlas_find_throw_index: int, current_laser: Variant, current_laser_end: Variant, current_laser_top: Variant, current_laser_top_end: Variant) -> Dictionary:
	var regions: Array = [current_laser, current_laser_end, current_laser_top, current_laser_top_end]
	var find_names: Array = ["laser-white", "laser-white-end", "laser-top", "laser-top-end"]
	var ops: Array = [["super_load"]]
	if super_throws:
		return {"ops": ops, "laser": regions[0], "laser_end": regions[1], "laser_top": regions[2], "laser_top_end": regions[3], "thrown_error": "SuperThrow", "thrown_stage": "super_load", "thrown_index": null}
	for i in 4:
		ops.append(["atlas_find", find_names[i]])
		if i == atlas_find_throw_index:
			return {"ops": ops, "laser": regions[0], "laser_end": regions[1], "laser_top": regions[2], "laser_top_end": regions[3], "thrown_error": "RuntimeException", "thrown_stage": "atlas_find", "thrown_index": i}
		regions[i] = atlas_find_results[i] if i < atlas_find_results.size() else null
	return {"ops": ops, "laser": regions[0], "laser_end": regions[1], "laser_top": regions[2], "laser_top_end": regions[3], "thrown_error": null, "thrown_stage": null, "thrown_index": null}

# RepairBeamWeapon.findTarget (N2919,
# RepairBeamWeapon.java:88-92): descriptor;
# closest damaged ally unit first when targetUnits,
# ally tile only when out is null and
# targetBuildings, air and ground ignored.
static func source_repair_beam_weapon_find_target_state(unit_null: bool, unit_team: Variant, x: float, y: float, target_range: float, air: bool, ground: bool, target_units: bool, target_buildings: bool, closest_result: Variant, closest_throws: bool, find_ally_tile_result: Variant, find_ally_tile_throws: bool) -> Dictionary:
	var ops: Array = []
	var out: Variant = null
	var closest_called := false
	if target_units:
		if unit_null:
			return {"ops": ops, "out": null, "result": null, "closest_called": false, "find_ally_tile_called": false, "thrown_error": "NullPointerException", "thrown_stage": "unit_team"}
		closest_called = true
		ops.append(["closest", unit_team, x, y, target_range])
		if closest_throws:
			return {"ops": ops, "out": null, "result": null, "closest_called": true, "find_ally_tile_called": false, "thrown_error": "ClosestThrow", "thrown_stage": "closest"}
		out = closest_result
	if out != null or not target_buildings:
		return {"ops": ops, "out": out, "result": out, "closest_called": closest_called, "find_ally_tile_called": false, "thrown_error": null, "thrown_stage": null}
	if unit_null:
		return {"ops": ops, "out": out, "result": null, "closest_called": closest_called, "find_ally_tile_called": false, "thrown_error": "NullPointerException", "thrown_stage": "unit_team"}
	ops.append(["find_ally_tile", unit_team, x, y, target_range])
	if find_ally_tile_throws:
		return {"ops": ops, "out": out, "result": null, "closest_called": closest_called, "find_ally_tile_called": true, "thrown_error": "FindAllyTileThrow", "thrown_stage": "find_ally_tile"}
	return {"ops": ops, "out": out, "result": find_ally_tile_result, "closest_called": closest_called, "find_ally_tile_called": true, "thrown_error": null, "thrown_stage": null}

# RepairBeamWeapon.checkTarget (N2919,
# RepairBeamWeapon.java:95-97): descriptor;
# negated validity, same team, range widened by
# half the unit hit size, x and y unused.
static func source_repair_beam_weapon_check_target_state(unit_null: bool, unit_team: Variant, unit_hit_size: float, target: Variant, x: float, y: float, target_range: float) -> Dictionary:
	if unit_null:
		return {"ops": [], "eff_range": null, "within_result": null, "team_read": false, "healthc_read": false, "damaged_read": false, "is_valid_read": false, "valid": null, "result": null, "thrown_error": "NullPointerException", "thrown_stage": "unit_hit_size"}
	var eff_range: float = PackedFloat32Array([target_range + PackedFloat32Array([unit_hit_size / 2.0])[0]])[0]
	if target == null:
		return {"ops": [], "eff_range": eff_range, "within_result": null, "team_read": false, "healthc_read": false, "damaged_read": false, "is_valid_read": false, "valid": null, "result": null, "thrown_error": "NullPointerException", "thrown_stage": "target_within"}
	var ops: Array = [["within", target.get("token"), eff_range]]
	var within: bool = target.get("within") == true
	if not within:
		return {"ops": ops, "eff_range": eff_range, "within_result": false, "team_read": false, "healthc_read": false, "damaged_read": false, "is_valid_read": false, "valid": false, "result": true, "thrown_error": null, "thrown_stage": null}
	if target.get("team") != unit_team:
		return {"ops": ops, "eff_range": eff_range, "within_result": true, "team_read": true, "healthc_read": false, "damaged_read": false, "is_valid_read": false, "valid": false, "result": true, "thrown_error": null, "thrown_stage": null}
	if target.get("is_healthc") != true:
		return {"ops": ops, "eff_range": eff_range, "within_result": true, "team_read": true, "healthc_read": true, "damaged_read": false, "is_valid_read": false, "valid": false, "result": true, "thrown_error": null, "thrown_stage": null}
	if target.get("damaged") != true:
		return {"ops": ops, "eff_range": eff_range, "within_result": true, "team_read": true, "healthc_read": true, "damaged_read": true, "is_valid_read": false, "valid": false, "result": true, "thrown_error": null, "thrown_stage": null}
	var valid: bool = target.get("is_valid") == true
	return {"ops": ops, "eff_range": eff_range, "within_result": true, "team_read": true, "healthc_read": true, "damaged_read": true, "is_valid_read": true, "valid": valid, "result": not valid, "thrown_error": null, "thrown_stage": null}

# RepairBeamWeapon.shoot (N2919,
# RepairBeamWeapon.java:100-102): descriptor;
# empty body, shooting is handled in update, every
# argument is ignored.
static func source_repair_beam_weapon_shoot_state(unit: Variant, mount: Variant, shoot_x: float, shoot_y: float, rotation: float) -> Dictionary:
	return {"ops": [], "result": null, "thrown_error": null, "thrown_stage": null}

# RepairBeamWeapon.update (N2925,
# RepairBeamWeapon.java:104-158): descriptor;
# super update first, manual aim limited and
# snapped by raycast, strength lerps toward the
# shoot leg, periodic heal effect, then heal.
static func source_repair_beam_weapon_update_state(super_throws: bool, unit_null: bool, unit_x: float, unit_y: float, unit_rotation: float, unit_team: Variant, weapon_x: float, weapon_y: float, mount_null: bool, mount_is_heal: bool, mount_shoot: bool, mount_target: Variant, auto_target: bool, rotate: bool, shoot_cone: float, heal_target: Variant, heal_aim_x: float, heal_aim_y: float, heal_last_end_x: float, heal_last_end_y: float, bullet_null: bool, bullet_range: float, target_buildings: bool, target_units: bool, raycast_builds: Dictionary, heal_strength: float, heal_effect_timer: float, time_delta: float, reload: float, heal_effect_null: bool, heal_color: Variant, heal_effect_throws: bool, heal_throws: bool, repair_speed: float, fraction_repair_speed: float, recent_damage_multiplier: float) -> Dictionary:
	var f32 := func(v: float) -> float: return PackedFloat32Array([v])[0]
	var ops: Array = [["super_update"]]
	var out: Dictionary = {"ops": ops, "weapon_rotation": null, "wx": null, "wy": null, "can_shoot": null, "heal_target": heal_target, "last_end_x": heal_last_end_x, "last_end_y": heal_last_end_y, "aim_angle": null, "within_result": null, "raycast_cells": [], "strength": heal_strength, "strength_num": null, "effect_timer": heal_effect_timer, "effect_fired": false, "base_amount": null, "heal_amount": null, "thrown_error": null, "thrown_stage": null}
	if super_throws:
		out["thrown_error"] = "SuperThrow"
		out["thrown_stage"] = "super_update"
		return out
	if unit_null:
		out["thrown_error"] = "NullPointerException"
		out["thrown_stage"] = "unit_rotation"
		return out
	var weapon_rotation: float = f32.call(unit_rotation - 90.0)
	var trns: Dictionary = source_math_state.source_angles_trns_vec(weapon_rotation, weapon_x, weapon_y)
	var wx: float = f32.call(unit_x + float(trns.get("x")))
	var wy: float = f32.call(unit_y + float(trns.get("y")))
	out["weapon_rotation"] = weapon_rotation
	out["wx"] = wx
	out["wy"] = wy
	if not mount_null and not mount_is_heal:
		out["thrown_error"] = "ClassCastException"
		out["thrown_stage"] = "mount_cast"
		return out
	if mount_null:
		out["thrown_error"] = "NullPointerException"
		out["thrown_stage"] = "mount_shoot"
		return out
	var can_shoot: bool = mount_shoot
	out["can_shoot"] = can_shoot
	var last_x: float = heal_last_end_x
	var last_y: float = heal_last_end_y
	if not auto_target:
		out["heal_target"] = null
		if can_shoot:
			last_x = heal_aim_x
			last_y = heal_aim_y
			out["last_end_x"] = last_x
			out["last_end_y"] = last_y
			if not rotate:
				var aim_angle: float = source_math_state.source_angles_angle(wx, wy, heal_aim_x, heal_aim_y)
				var within: bool = source_math_state.source_angles_within(aim_angle, unit_rotation, shoot_cone)
				out["aim_angle"] = aim_angle
				out["within_result"] = within
				if not within:
					can_shoot = false
					out["can_shoot"] = false
		var sub_x: float = f32.call(last_x - wx)
		var sub_y: float = f32.call(last_y - wy)
		if bullet_null:
			out["last_end_x"] = sub_x
			out["last_end_y"] = sub_y
			out["thrown_error"] = "NullPointerException"
			out["thrown_stage"] = "bullet_range"
			return out
		var len2: float = f32.call(f32.call(sub_x * sub_x) + f32.call(sub_y * sub_y))
		var limit2: float = f32.call(bullet_range * bullet_range)
		if len2 > limit2:
			var scl: float = f32.call(sqrt(f32.call(limit2 / len2)))
			sub_x = f32.call(sub_x * scl)
			sub_y = f32.call(sub_y * scl)
		last_x = f32.call(sub_x + wx)
		last_y = f32.call(sub_y + wy)
		out["last_end_x"] = last_x
		out["last_end_y"] = last_y
		if target_buildings:
			ops.append(["raycast_each_world", wx, wy, last_x, last_y])
			var cells: Array = []
			var x1: int = _repair_beam_to_tile(wx)
			var y1: int = _repair_beam_to_tile(wy)
			var x2: int = _repair_beam_to_tile(last_x)
			var y2: int = _repair_beam_to_tile(last_y)
			var cx: int = x1
			var cy: int = y1
			var dx: int = absi(x2 - cx)
			var sx: int = 1 if cx < x2 else -1
			var dy: int = absi(y2 - cy)
			var sy: int = 1 if cy < y2 else -1
			var err: int = dx - dy
			while true:
				cells.append([cx, cy])
				var build: Variant = raycast_builds.get(str(cx) + "," + str(cy))
				var accepted: bool = false
				if build != null and build.get("team") == unit_team and build.get("damaged") == true:
					accepted = true
					out["heal_target"] = build.get("token")
					last_x = float(cx * 8)
					last_y = float(cy * 8)
					out["last_end_x"] = last_x
					out["last_end_y"] = last_y
				if accepted:
					break
				if cx == x2 and cy == y2:
					break
				var e2: int = 2 * err
				if e2 > -dy:
					err -= dy
					cx += sx
				if e2 < dx:
					err += dx
					cy += sy
			out["raycast_cells"] = cells
	var strength_num: float = 1.0 if (mount_target != null if auto_target else can_shoot) else 0.0
	var prod: float = f32.call(0.2 * time_delta)
	var factor: float = NAN if is_nan(prod) else clampf(prod, 0.0, 1.0)
	var strength: float = f32.call(heal_strength + f32.call((strength_num - heal_strength) * factor))
	out["strength_num"] = strength_num
	out["strength"] = strength
	var timer: float = heal_effect_timer
	if can_shoot and mount_target != null and mount_target.get("is_building") == true and mount_target.get("damaged") == true:
		timer = f32.call(timer + time_delta)
		out["effect_timer"] = timer
		if timer >= reload:
			if heal_effect_null:
				out["thrown_error"] = "NullPointerException"
				out["thrown_stage"] = "heal_effect_at"
				return out
			ops.append(["heal_effect_at", mount_target.get("x"), mount_target.get("y"), 0.0, heal_color, mount_target.get("block")])
			if heal_effect_throws:
				out["thrown_error"] = "HealEffectThrow"
				out["thrown_stage"] = "heal_effect_at"
				return out
			out["effect_fired"] = true
			out["effect_timer"] = 0.0
	if can_shoot and mount_target != null and mount_target.get("is_healthc") == true:
		var leg1: float = f32.call(f32.call(repair_speed * strength) * time_delta)
		var leg2: float = f32.call(f32.call(f32.call(f32.call(fraction_repair_speed * strength) * time_delta) * float(mount_target.get("max_health"))) / 100.0)
		var base_amount: float = f32.call(leg1 + leg2)
		var multiplier: float = recent_damage_multiplier if (mount_target.get("is_building") == true and mount_target.get("was_recently_damaged") == true) else 1.0
		var heal_amount: float = f32.call(multiplier * base_amount)
		out["base_amount"] = base_amount
		out["heal_amount"] = heal_amount
		ops.append(["heal", mount_target.get("token"), heal_amount])
		if heal_throws:
			out["thrown_error"] = "HealThrow"
			out["thrown_stage"] = "heal"
			return out
	return out

static func _repair_beam_to_tile(coord: float) -> int:
	var v: float = PackedFloat32Array([coord / 8.0])[0]
	if is_nan(v):
		return 0
	var r: float = floor(v + 0.5)
	if r > 2147483647.0:
		return 2147483647
	if r < -2147483648.0:
		return -2147483648
	return int(r)
# RepairBeamWeapon.draw (N2955, RepairBeamWeapon.java:
# 161-177): ops-descriptor; super draw first, the heal
# cast runs before the canShoot gate, weaponRotation
# ignores mount rotation while the beam angle adds it,
# a null or controllable target passes null, beam width
# adds absin(widthSinScl, widthSinMag) at Time.time, z
# restore is skipped on a beam throw.
static func source_repair_beam_weapon_draw_state(super_throws: bool, unit_null: bool, mount_null: bool, mount_is_heal: bool, can_shoot: bool, unit_rotation: float, unit_x: float, unit_y: float, weapon_x: float, weapon_y: float, mount_rotation: float, shoot_y: float, unit_id: int, mount_target: Variant, mount_target_sized: bool, controllable: bool, unit_team: Variant, heal_strength: float, pulse_stroke: float, pulse_radius: float, beam_width: float, width_sin_scl: float, width_sin_mag: float, time: float, heal_last_end: Variant, heal_offset: Variant, laser_color: Variant, laser_top_color: Variant, laser: Variant, laser_end: Variant, laser_top: Variant, laser_top_end: Variant, prior_z: float, beam_throws: bool) -> Dictionary:
	var f32 := func(v: float) -> float: return PackedFloat32Array([v])[0]
	var out: Dictionary = {"ops": [["super_draw"]], "can_shoot": null, "weapon_rotation": null, "wx": null, "wy": null, "z_saved": null, "beam_angle": null, "beam_target": null, "beam_width_value": null, "z_restored": false, "thrown_error": null, "thrown_stage": null}
	if super_throws:
		out["thrown_error"] = "SuperThrow"
		out["thrown_stage"] = "super_draw"
		return out
	if not mount_null and not mount_is_heal:
		out["thrown_error"] = "ClassCastException"
		out["thrown_stage"] = "mount_cast"
		return out
	if unit_null:
		out["thrown_error"] = "NullPointerException"
		out["thrown_stage"] = "unit_can_shoot"
		return out
	out["can_shoot"] = can_shoot
	if not can_shoot:
		return out
	var weapon_rotation: float = f32.call(unit_rotation - 90.0)
	out["weapon_rotation"] = weapon_rotation
	var trns: Dictionary = source_math_state.source_angles_trns_vec(weapon_rotation, weapon_x, weapon_y)
	var wx: float = f32.call(unit_x + float(trns.get("x", 0.0)))
	var wy: float = f32.call(unit_y + float(trns.get("y", 0.0)))
	out["wx"] = wx
	out["wy"] = wy
	out["z_saved"] = prior_z
	if mount_null:
		out["thrown_error"] = "NullPointerException"
		out["thrown_stage"] = "mount_rotation"
		return out
	var beam_angle: float = f32.call(unit_rotation + mount_rotation)
	out["beam_angle"] = beam_angle
	var beam_target: Variant = null
	if mount_target != null and not controllable:
		if not mount_target_sized:
			out["thrown_error"] = "ClassCastException"
			out["thrown_stage"] = "target_cast"
			return out
		beam_target = mount_target
	out["beam_target"] = beam_target
	var absin_value: float = f32.call((source_math_state.source_arc_mathf_sin_scaled(time, f32.call(width_sin_scl * 2.0), width_sin_mag) + width_sin_mag) / 2.0)
	var beam_width_value: float = f32.call(beam_width + absin_value)
	out["beam_width_value"] = beam_width_value
	out["ops"].append(["draw_beam", wx, wy, beam_angle, shoot_y, unit_id, beam_target, unit_team, heal_strength, pulse_stroke, pulse_radius, beam_width_value, heal_last_end, heal_offset, laser_color, laser_top_color, laser, laser_end, laser_top, laser_top_end])
	if beam_throws:
		out["thrown_error"] = "BeamThrow"
		out["thrown_stage"] = "draw_beam"
		return out
	out["ops"].append(["draw_z", prior_z])
	out["z_restored"] = true
	return out


# RepairBeamWeapon.init (N2919,
# RepairBeamWeapon.java:180-183): descriptor;
# super init first, then the bullet heal percent
# is overwritten unconditionally.
static func source_repair_beam_weapon_init_state(always_continuous: bool, continuous: bool, bullet_null: bool, current_heal_percent: float, fraction_repair_speed: float) -> Dictionary:
	var out_continuous: bool = true if always_continuous else continuous
	if bullet_null:
		return {"ops": [["super_init"]], "continuous": out_continuous, "heal_percent": current_heal_percent, "thrown_error": "NullPointerException", "thrown_stage": "bullet_heal_percent"}
	return {"ops": [["super_init"]], "continuous": out_continuous, "heal_percent": fraction_repair_speed, "thrown_error": null, "thrown_stage": null}

# BuildWeapon.update (N2920, BuildWeapon.java:
# 31-47): descriptor; mount shoot and rotate are
# assigned before the unit is read, aim follows the
# build plan while building else the front trns
# legs, super update runs last on both legs.
static func source_build_weapon_update_state(unit_null: bool, mount_null: bool, mount_shoot: bool, mount_rotate: bool, actively_building: bool, build_plan_first: Variant, build_plan_second: Variant, unit_x: float, unit_y: float, unit_rotation: float, weapon_x: float, weapon_y: float, shoot_x: float, shoot_y: float, base_rotation: float, mount_aim_x: float, mount_aim_y: float, super_throws: bool) -> Dictionary:
	if mount_null:
		return {"ops": [], "mount_shoot": mount_shoot, "mount_rotate": mount_rotate, "aim_x": mount_aim_x, "aim_y": mount_aim_y, "weapon_rotation": null, "super_called": false, "thrown_error": "NullPointerException", "thrown_stage": "mount_shoot"}
	if unit_null:
		return {"ops": [], "mount_shoot": false, "mount_rotate": true, "aim_x": mount_aim_x, "aim_y": mount_aim_y, "weapon_rotation": null, "super_called": false, "thrown_error": "NullPointerException", "thrown_stage": "unit_actively_building"}
	var aim_x: float = mount_aim_x
	var aim_y: float = mount_aim_y
	var weapon_rotation: Variant = null
	if actively_building:
		if build_plan_first == null:
			return {"ops": [], "mount_shoot": false, "mount_rotate": true, "aim_x": aim_x, "aim_y": aim_y, "weapon_rotation": null, "super_called": false, "thrown_error": "NullPointerException", "thrown_stage": "build_plan_drawx"}
		aim_x = float(build_plan_first.get("drawx"))
		if build_plan_second == null:
			return {"ops": [], "mount_shoot": false, "mount_rotate": true, "aim_x": aim_x, "aim_y": aim_y, "weapon_rotation": null, "super_called": false, "thrown_error": "NullPointerException", "thrown_stage": "build_plan_drawy"}
		aim_y = float(build_plan_second.get("drawy"))
	else:
		weapon_rotation = PackedFloat32Array([PackedFloat32Array([unit_rotation - 90.0])[0] + base_rotation])[0]
		var base_offset: Dictionary = source_math_state.source_angles_trns_vec(PackedFloat32Array([unit_rotation - 90.0])[0], weapon_x, weapon_y)
		var shoot_offset: Dictionary = source_math_state.source_angles_trns_vec(weapon_rotation, shoot_x, shoot_y)
		aim_x = PackedFloat32Array([PackedFloat32Array([unit_x + float(base_offset.get("x", 0.0))])[0] + float(shoot_offset.get("x", 0.0))])[0]
		aim_y = PackedFloat32Array([PackedFloat32Array([unit_y + float(base_offset.get("y", 0.0))])[0] + float(shoot_offset.get("y", 0.0))])[0]
	if super_throws:
		return {"ops": [["super_update"]], "mount_shoot": false, "mount_rotate": true, "aim_x": aim_x, "aim_y": aim_y, "weapon_rotation": weapon_rotation, "super_called": true, "thrown_error": "SuperThrow", "thrown_stage": "super_update"}
	return {"ops": [["super_update"]], "mount_shoot": false, "mount_rotate": true, "aim_x": aim_x, "aim_y": aim_y, "weapon_rotation": weapon_rotation, "super_called": true, "thrown_error": null, "thrown_stage": null}

# BuildWeapon.draw (N2955, BuildWeapon.java:50-66):
# ops-descriptor; super draw runs first unconditionally,
# the building gate only guards the beam leg, z is saved
# inside the gate and restored after the beam, so a beam
# throw leaves z unrestored.
static func source_build_weapon_draw_state(super_throws: bool, unit_null: bool, actively_building: bool, rotate: bool, mount_null: bool, mount_rotation: float, mount_recoil: float, unit_rotation: float, unit_x: float, unit_y: float, weapon_x: float, weapon_y: float, shoot_x: float, shoot_y: float, prior_z: float, beam_throws: bool) -> Dictionary:
	var f32 := func(v: float) -> float: return PackedFloat32Array([v])[0]
	var out: Dictionary = {"ops": [["super_draw"]], "gate": null, "z_saved": null, "rotation": null, "weapon_rotation": null, "wx": null, "wy": null, "px": null, "py": null, "z_restored": false, "thrown_error": null, "thrown_stage": null}
	if super_throws:
		out["thrown_error"] = "SuperThrow"
		out["thrown_stage"] = "super_draw"
		return out
	if unit_null:
		out["thrown_error"] = "NullPointerException"
		out["thrown_stage"] = "unit_actively_building"
		return out
	out["gate"] = actively_building
	if not actively_building:
		return out
	out["z_saved"] = prior_z
	var rotation: float = f32.call(unit_rotation - 90.0)
	out["rotation"] = rotation
	if rotate and mount_null:
		out["thrown_error"] = "NullPointerException"
		out["thrown_stage"] = "mount_rotation"
		return out
	var weapon_rotation: float = f32.call(rotation + (mount_rotation if rotate else 0.0))
	out["weapon_rotation"] = weapon_rotation
	if mount_null:
		out["thrown_error"] = "NullPointerException"
		out["thrown_stage"] = "mount_recoil"
		return out
	var base_offset: Dictionary = source_math_state.source_angles_trns_vec(rotation, weapon_x, weapon_y)
	var recoil_offset: Dictionary = source_math_state.source_angles_trns_vec(weapon_rotation, 0.0, -mount_recoil)
	var wx: float = f32.call(f32.call(unit_x + float(base_offset.get("x", 0.0))) + float(recoil_offset.get("x", 0.0)))
	var wy: float = f32.call(f32.call(unit_y + float(base_offset.get("y", 0.0))) + float(recoil_offset.get("y", 0.0)))
	out["wx"] = wx
	out["wy"] = wy
	var shoot_offset: Dictionary = source_math_state.source_angles_trns_vec(weapon_rotation, shoot_x, shoot_y)
	var px: float = f32.call(wx + float(shoot_offset.get("x", 0.0)))
	var py: float = f32.call(wy + float(shoot_offset.get("y", 0.0)))
	out["px"] = px
	out["py"] = py
	out["ops"].append(["draw_building_beam", px, py])
	if beam_throws:
		out["thrown_error"] = "BeamThrow"
		out["thrown_stage"] = "draw_building_beam"
		return out
	out["ops"].append(["draw_z", prior_z])
	out["z_restored"] = true
	return out

# MineWeapon.update (N2920, MineWeapon.java:
# 30-46): descriptor; mount shoot and rotate are
# assigned before the unit is read, aim follows the
# mine tile while mining else the front trns legs,
# super update runs last on both legs.
static func source_mine_weapon_update_state(unit_null: bool, mount_null: bool, mount_shoot: bool, mount_rotate: bool, mining: bool, mine_tile_first: Variant, mine_tile_second: Variant, unit_x: float, unit_y: float, unit_rotation: float, weapon_x: float, weapon_y: float, shoot_x: float, shoot_y: float, base_rotation: float, mount_aim_x: float, mount_aim_y: float, super_throws: bool) -> Dictionary:
	if mount_null:
		return {"ops": [], "mount_shoot": mount_shoot, "mount_rotate": mount_rotate, "aim_x": mount_aim_x, "aim_y": mount_aim_y, "weapon_rotation": null, "super_called": false, "thrown_error": "NullPointerException", "thrown_stage": "mount_shoot"}
	if unit_null:
		return {"ops": [], "mount_shoot": false, "mount_rotate": true, "aim_x": mount_aim_x, "aim_y": mount_aim_y, "weapon_rotation": null, "super_called": false, "thrown_error": "NullPointerException", "thrown_stage": "unit_mining"}
	var aim_x: float = mount_aim_x
	var aim_y: float = mount_aim_y
	var weapon_rotation: Variant = null
	if mining:
		if mine_tile_first == null:
			return {"ops": [], "mount_shoot": false, "mount_rotate": true, "aim_x": aim_x, "aim_y": aim_y, "weapon_rotation": null, "super_called": false, "thrown_error": "NullPointerException", "thrown_stage": "mine_tile_drawx"}
		aim_x = float(mine_tile_first.get("drawx"))
		if mine_tile_second == null:
			return {"ops": [], "mount_shoot": false, "mount_rotate": true, "aim_x": aim_x, "aim_y": aim_y, "weapon_rotation": null, "super_called": false, "thrown_error": "NullPointerException", "thrown_stage": "mine_tile_drawy"}
		aim_y = float(mine_tile_second.get("drawy"))
	else:
		weapon_rotation = PackedFloat32Array([PackedFloat32Array([unit_rotation - 90.0])[0] + base_rotation])[0]
		var base_offset: Dictionary = source_math_state.source_angles_trns_vec(PackedFloat32Array([unit_rotation - 90.0])[0], weapon_x, weapon_y)
		var shoot_offset: Dictionary = source_math_state.source_angles_trns_vec(weapon_rotation, shoot_x, shoot_y)
		aim_x = PackedFloat32Array([PackedFloat32Array([unit_x + float(base_offset.get("x", 0.0))])[0] + float(shoot_offset.get("x", 0.0))])[0]
		aim_y = PackedFloat32Array([PackedFloat32Array([unit_y + float(base_offset.get("y", 0.0))])[0] + float(shoot_offset.get("y", 0.0))])[0]
	if super_throws:
		return {"ops": [["super_update"]], "mount_shoot": false, "mount_rotate": true, "aim_x": aim_x, "aim_y": aim_y, "weapon_rotation": weapon_rotation, "super_called": true, "thrown_error": "SuperThrow", "thrown_stage": "super_update"}
	return {"ops": [["super_update"]], "mount_shoot": false, "mount_rotate": true, "aim_x": aim_x, "aim_y": aim_y, "weapon_rotation": weapon_rotation, "super_called": true, "thrown_error": null, "thrown_stage": null}

# MineWeapon.draw (N2955, MineWeapon.java:49-65):
# ops-descriptor; super draw first, mining gate guards
# the beam leg, sY adds absin(time, 1.1, 0.5), the type
# is read only at the beam call after px/py, z restore
# is skipped on any throw inside the gate.
static func source_mine_weapon_draw_state(super_throws: bool, unit_null: bool, mining: bool, rotate: bool, mount_null: bool, mount_rotation: float, mount_recoil: float, unit_rotation: float, unit_x: float, unit_y: float, weapon_x: float, weapon_y: float, shoot_x: float, shoot_y: float, time: float, unit_type_null: bool, prior_z: float, beam_throws: bool) -> Dictionary:
	var f32 := func(v: float) -> float: return PackedFloat32Array([v])[0]
	var out: Dictionary = {"ops": [["super_draw"]], "gate": null, "z_saved": null, "rotation": null, "weapon_rotation": null, "wx": null, "wy": null, "s_y": null, "px": null, "py": null, "z_restored": false, "thrown_error": null, "thrown_stage": null}
	if super_throws:
		out["thrown_error"] = "SuperThrow"
		out["thrown_stage"] = "super_draw"
		return out
	if unit_null:
		out["thrown_error"] = "NullPointerException"
		out["thrown_stage"] = "unit_mining"
		return out
	out["gate"] = mining
	if not mining:
		return out
	out["z_saved"] = prior_z
	var rotation: float = f32.call(unit_rotation - 90.0)
	out["rotation"] = rotation
	if rotate and mount_null:
		out["thrown_error"] = "NullPointerException"
		out["thrown_stage"] = "mount_rotation"
		return out
	var weapon_rotation: float = f32.call(rotation + (mount_rotation if rotate else 0.0))
	out["weapon_rotation"] = weapon_rotation
	if mount_null:
		out["thrown_error"] = "NullPointerException"
		out["thrown_stage"] = "mount_recoil"
		return out
	var base_offset: Dictionary = source_math_state.source_angles_trns_vec(rotation, weapon_x, weapon_y)
	var recoil_offset: Dictionary = source_math_state.source_angles_trns_vec(weapon_rotation, 0.0, -mount_recoil)
	var wx: float = f32.call(f32.call(unit_x + float(base_offset.get("x", 0.0))) + float(recoil_offset.get("x", 0.0)))
	var wy: float = f32.call(f32.call(unit_y + float(base_offset.get("y", 0.0))) + float(recoil_offset.get("y", 0.0)))
	out["wx"] = wx
	out["wy"] = wy
	var absin_value: float = f32.call((source_math_state.source_arc_mathf_sin_scaled(time, 2.2, 0.5) + 0.5) / 2.0)
	var s_y: float = f32.call(shoot_y + absin_value)
	out["s_y"] = s_y
	var shoot_offset: Dictionary = source_math_state.source_angles_trns_vec(weapon_rotation, shoot_x, s_y)
	var px: float = f32.call(wx + float(shoot_offset.get("x", 0.0)))
	var py: float = f32.call(wy + float(shoot_offset.get("y", 0.0)))
	out["px"] = px
	out["py"] = py
	if unit_type_null:
		out["thrown_error"] = "NullPointerException"
		out["thrown_stage"] = "unit_type"
		return out
	out["ops"].append(["draw_mining_beam", px, py])
	if beam_throws:
		out["thrown_error"] = "BeamThrow"
		out["thrown_stage"] = "draw_mining_beam"
		return out
	out["ops"].append(["draw_z", prior_z])
	out["z_restored"] = true
	return out

static func set_rotation_state(mount_states: Array, source_rotation: float) -> Dictionary:
	var mounts: Array = []
	for index in mount_states.size():
		var mount_state: Dictionary = mount_states[index]
		mounts.append({
			"index": index,
			"weapon": str(mount_state.get("weapon", "weapon%d" % index)),
			"assignment": "mount.rotation = rotation;",
			"sourceParameter": "rotation",
			"rotation": source_rotation,
		})
	return {
		"method": "void setWeaponRotation(float rotation){",
		"loop": "for(WeaponMount mount : mounts){",
		"mounts": mounts,
	}

static func control_state(mount_states: Array, rotate_value: bool, shoot_value: bool) -> Dictionary:
	var mounts: Array = []
	for index in mount_states.size():
		var mount_state: Dictionary = mount_states[index]
		var controllable := bool(mount_state.get("controllable", true))
		mounts.append({
			"index": index,
			"weapon": str(mount_state.get("weapon", "weapon%d" % index)),
			"controlled": controllable,
			"guard": "if(mount.weapon.controllable){",
			"rotateAssignment": "mount.rotate = rotate;",
			"shootAssignment": "mount.shoot = shoot;",
			"rotate": rotate_value if controllable else bool(mount_state.get("rotate", false)),
			"shoot": shoot_value if controllable else bool(mount_state.get("shoot", false)),
		})
	return {
		"controlMethod": "void controlWeapons(boolean rotate, boolean shoot){",
		"loop": "for(WeaponMount mount : mounts){",
		"isRotate": rotate_value,
		"isShooting": shoot_value,
		"mounts": mounts,
	}

static func control_rotate_shoot_state(mount_states: Array, rotate_shoot: bool) -> Dictionary:
	var weapon_control_state := control_state(mount_states, rotate_shoot, rotate_shoot)
	weapon_control_state["delegate"] = "controlWeapons(rotateShoot, rotateShoot);"
	weapon_control_state["rotateShootMethod"] = "void controlWeapons(boolean rotateShoot){"
	weapon_control_state["rotateShootDelegate"] = "controlWeapons(rotateShoot, rotateShoot);"
	return weapon_control_state

static func aim_state(mount_states: Array, unit_x: float, unit_y: float, target_x: float, target_y: float, aim_dst: float) -> Dictionary:
	var aim_vector := Vector2(target_x, target_y) - Vector2(unit_x, unit_y)
	if aim_vector.length() < aim_dst and aim_vector.length_squared() > 0.0:
		aim_vector = aim_vector.normalized() * aim_dst
	var final_x := aim_vector.x + unit_x
	var final_y := aim_vector.y + unit_y
	var mounts: Array = []
	for index in mount_states.size():
		var mount_state: Dictionary = mount_states[index]
		var controllable := bool(mount_state.get("controllable", true))
		mounts.append({
			"index": index,
			"weapon": str(mount_state.get("weapon", "weapon%d" % index)),
			"controlled": controllable,
			"guard": "mount.weapon.controllable",
			"aimXAssignment": "mount.aimX = x;",
			"aimYAssignment": "mount.aimY = y;",
			"aimX": final_x if controllable else float(mount_state.get("aimX", 0.0)),
			"aimY": final_y if controllable else float(mount_state.get("aimY", 0.0)),
		})
	return {
		"floatMethod": "void aim(float x, float y){",
		"tmp": "Tmp.v1.set(x, y).sub(this.x, this.y);",
		"minDistance": "if(Tmp.v1.len() < type.aimDst) Tmp.v1.setLength(type.aimDst);",
		"zeroVectorSetLength": "return (oldLen2 == 0 || oldLen2 == len2) ? this : scl((float)Math.sqrt(len2 / oldLen2));",
		"aimX": final_x,
		"aimY": final_y,
		"mounts": mounts,
	}

static func aim_position_state(mount_states: Array, unit_x: float, unit_y: float, position_x: float, position_y: float, aim_dst: float) -> Dictionary:
	var weapon_aim_state := aim_state(mount_states, unit_x, unit_y, position_x, position_y, aim_dst)
	weapon_aim_state["positionMethod"] = "void aim(Position pos){"
	weapon_aim_state["positionDelegate"] = "aim(pos.getX(), pos.getY());"
	return weapon_aim_state

static func can_shoot_state(disarmed_value: bool) -> Dictionary:
	var can_shoot := not disarmed_value
	return {
		"canShootMethod": "boolean canShoot(){",
		"return": "return !disarmed;",
		"disarmed": disarmed_value,
		"canShoot": can_shoot,
	}

static func remove_continuous_bullet_cleanup_state(mount_states: Array, unit_id: int) -> Dictionary:
	var mounts: Array = []
	for index in mount_states.size():
		var mount_state: Dictionary = mount_states[index]
		var bullet_state: Dictionary = mount_state.get("bullet", {})
		var has_bullet := not bullet_state.is_empty()
		var owns_bullet := has_bullet and int(bullet_state.get("owner", -1)) == unit_id
		var continuous := bool(mount_state.get("continuous", false))
		var cleanup := continuous and has_bullet and owns_bullet
		var result_bullet = null
		var bullet_time = null
		if has_bullet:
			bullet_time = float(bullet_state.get("lifetime", 0.0)) - 10.0
			if not cleanup:
				bullet_time = float(bullet_state.get("time", 0.0))
				result_bullet = {
					"owner": int(bullet_state.get("owner", -1)),
					"time": bullet_time,
					"lifetime": float(bullet_state.get("lifetime", 0.0)),
				}
		mounts.append({
			"index": index,
			"weapon": str(mount_state.get("weapon", "weapon%d" % index)),
			"guard": "if(mount.weapon.continuous && mount.bullet != null && mount.bullet.owner == self()){",
			"continuous": continuous,
			"hadBullet": has_bullet,
			"ownsBullet": owns_bullet,
			"cleanup": cleanup,
			"timeAssignment": "mount.bullet.time = mount.bullet.lifetime - 10f;",
			"clearAssignment": "mount.bullet = null;",
			"bulletTime": bullet_time,
			"bullet": result_bullet,
		})
	return {
		"removeMethod": "public void remove(){",
		"loop": "for(WeaponMount mount : mounts){",
		"unit": unit_id,
		"mounts": mounts,
	}

static func remove_sound_stop_state(mount_states: Array) -> Dictionary:
	var mounts: Array = []
	for index in mount_states.size():
		var mount_state: Dictionary = mount_states[index]
		var has_sound := bool(mount_state.get("sound", false))
		var stop_call = null
		if has_sound:
			stop_call = {
				"call": "mount.sound.stop();",
				"method": "public void stop(){",
				"idGuard": "if(id != -1){",
				"effects": ["Core.audio.stop(id);", "id = -1;", "volume = 0f;"],
			}
		mounts.append({
			"index": index,
			"weapon": str(mount_state.get("weapon", "weapon%d" % index)),
			"guard": "if(mount.sound != null){",
			"hasSound": has_sound,
			"stopCall": stop_call,
		})
	return {
		"loop": "for(WeaponMount mount : mounts){",
		"mounts": mounts,
	}

static func update_dispatch_state(mount_states: Array, unit_id: int) -> Dictionary:
	var dispatches: Array = []
	for index in mount_states.size():
		var mount_state: Dictionary = mount_states[index]
		dispatches.append({
			"index": index,
			"weapon": str(mount_state.get("weapon", "weapon%d" % index)),
			"unit": unit_id,
			"call": "mount.weapon.update(self(), mount);",
			"unitArg": "self()",
			"mountArg": "mount",
			"weaponUpdateMethod": "public void update(Unit unit, WeaponMount mount){",
		})
	return {
		"updateComment": "/** Update shooting and rotation for this unit. */",
		"updateOverride": "@Override\n    public void update(){",
		"loop": "for(WeaponMount mount : mounts){",
		"mountsField": "@SyncLocal WeaponMount[] mounts = {};",
		"dispatches": dispatches,
	}
