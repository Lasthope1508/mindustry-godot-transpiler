extends RefCounted
class_name SourceWavesState


# Waves family (N2683, batch C8-41, C8-32 SLOT-C1 -- Tier C).
# Waves.get() (Waves.java:17-256): the default spawn table,
# built lazily once and cached in the spawns field. All inputs
# are precomputed frame values -- no live game object is read.
# Waves.generate full body is N2882 (frame F5, arc Rand
# bit-exact) at the end of this file.

# SpawnGroup field defaults (SpawnGroup.java:23-48): end and
# unitScaling default to never (Integer.MAX_VALUE; the float
# field holds the float32 conversion 2147483648.0), begin 0,
# spacing 1, max 40, shields/shieldScaling 0, unitAmount 1,
# spawn -1, payloads/effect/items/team null. The table below
# passes every field Java sets; _group fills the rest.
static func _group(type_name: String, begin: int, end: int, spacing: int, max_amount: int, unit_scaling: float, shields: float, shield_scaling: float, unit_amount: int, effect: Variant, items: Variant) -> Dictionary:
	return {
		"type": type_name,
		"end": end,
		"begin": begin,
		"spacing": spacing,
		"max": max_amount,
		"unitScaling": unit_scaling,
		"shields": shields,
		"shieldScaling": shield_scaling,
		"unitAmount": unit_amount,
		"spawn": -1,
		"payloads": null,
		"effect": effect,
		"items": items,
		"team": null,
	}


# Waves.get() (Waves.java:17-256):
#     public Seq<SpawnGroup> get(){
#         if(spawns == null && dagger != null){
#             spawns = Seq.with( ... 28 groups ... );
#         }
#         return spawns == null ? new Seq<>() : spawns;
# Frame: cached_spawns is the spawns field (null until built),
# dagger_present is the precomputed UnitTypes.dagger != null
# guard. The cached table is returned as-is (same Array), the
# freshly built table is cached and returned as the same Array,
# and with no dagger a fresh empty Array is returned while the
# cache stays null -- Java aliasing preserved exactly.
static func source_waves_get_state(cached_spawns: Variant, dagger_present: bool) -> Dictionary:
	var spawns: Variant = cached_spawns
	if spawns == null and dagger_present:
		spawns = [
		_group("dagger", 0, 10, 1, 30, 2.0, 0.0, 0.0, 1, null, null),
		_group("crawler", 4, 13, 1, 40, 1.5, 0.0, 0.0, 2, null, null),
		_group("flare", 12, 16, 1, 40, 1.0, 0.0, 0.0, 1, null, null),
		_group("dagger", 11, 2147483647, 2, 4, 1.7, 0.0, 25.0, 1, null, null),
		_group("pulsar", 13, 2147483647, 3, 25, 0.5, 0.0, 0.0, 1, null, null),
		_group("mace", 7, 30, 3, 40, 2.0, 0.0, 0.0, 1, null, null),
		_group("dagger", 12, 2147483647, 2, 14, 1.0, 0.0, 20.0, 4, null, null),
		_group("mace", 28, 40, 3, 40, 1.0, 0.0, 20.0, 1, null, null),
		_group("spiroct", 45, 2147483647, 3, 10, 1.0, 100.0, 30.0, 1, "overdrive", null),
		_group("pulsar", 120, 2147483647, 2, 40, 3.0, 0.0, 0.0, 5, "overdrive", null),
		_group("flare", 16, 2147483647, 2, 20, 1.0, 0.0, 20.0, 1, null, null),
		_group("quasar", 82, 2147483647, 3, 40, 3.0, 0.0, 30.0, 4, "overdrive", null),
		_group("pulsar", 41, 2147483647, 5, 25, 3.0, 640.0, 0.0, 1, null, null),
		_group("fortress", 40, 2147483647, 5, 20, 2.0, 0.0, 30.0, 2, null, null),
		_group("nova", 35, 60, 3, 40, 2147483648.0, 0.0, 0.0, 4, "overdrive", {"item": "blastCompound", "amount": 60}),
		_group("dagger", 42, 130, 3, 30, 2147483648.0, 0.0, 0.0, 4, "overdrive", {"item": "pyratite", "amount": 100}),
		_group("horizon", 40, 2147483647, 2, 40, 2.0, 0.0, 20.0, 2, null, null),
		_group("flare", 50, 2147483647, 5, 20, 3.0, 100.0, 10.0, 4, "overdrive", null),
		_group("zenith", 50, 2147483647, 5, 16, 3.0, 0.0, 30.0, 2, null, null),
		_group("nova", 53, 2147483647, 4, 40, 3.0, 0.0, 30.0, 2, null, null),
		_group("atrax", 31, 2147483647, 3, 40, 1.0, 0.0, 10.0, 4, null, null),
		_group("scepter", 41, 2147483647, 30, 40, 1.0, 0.0, 30.0, 1, null, null),
		_group("reign", 81, 2147483647, 40, 40, 1.0, 0.0, 30.0, 1, null, null),
		_group("antumbra", 120, 2147483647, 40, 40, 1.0, 0.0, 30.0, 1, null, null),
		_group("vela", 100, 2147483647, 30, 40, 1.0, 0.0, 30.0, 1, null, null),
		_group("corvus", 145, 2147483647, 35, 40, 1.0, 100.0, 30.0, 1, null, null),
		_group("horizon", 90, 2147483647, 4, 40, 3.0, 40.0, 30.0, 2, null, null),
		_group("toxopid", 210, 2147483647, 35, 40, 1.0, 1000.0, 35.0, 1, null, null),
		]
	return {"spawns": spawns if spawns != null else [], "cached_spawns": spawns}

# Waves.generate(float) (N2866, Waves.java:258-261): frame
# F5 delegate only; full body is C7. Power curve 1.12,
# fresh Rand, attack=false; callee result verbatim.
static func source_waves_generate_state(difficulty: float, callee_result: Variant) -> Dictionary:
	var scaled: float = PackedFloat32Array([pow(difficulty, 1.12)])[0]
	return {"spawns": callee_result, "scaled_difficulty": scaled, "rand_new": true, "attack": false, "ops": [["generate", scaled, "new_rand", false]]}

# Waves.generate(float,Rand,boolean) (N2866, Waves.java:
# 263-265): frame F5 delegate, airOnly=false.
static func source_waves_generate_rand_attack_state(difficulty: float, rand: Variant, attack: bool, callee_result: Variant) -> Dictionary:
	return {"spawns": callee_result, "difficulty": difficulty, "rand": rand, "attack": attack, "air_only": false, "ops": [["generate", difficulty, rand, attack, false]]}

# Waves.generate(float,Rand,boolean,boolean) (N2866,
# Waves.java:267-269): frame F5 delegate, naval=false;
# the 5-arg full body is C7, not ported here.
static func source_waves_generate_rand_attack_air_state(difficulty: float, rand: Variant, attack: bool, air_only: bool, callee_result: Variant) -> Dictionary:
	return {"spawns": callee_result, "difficulty": difficulty, "rand": rand, "attack": attack, "air_only": air_only, "naval": false, "ops": [["generate", difficulty, rand, attack, air_only, false]]}

# Waves.generate full body (N2882, Waves.java:271-444),
# frame F5: the caller supplies difficulty, the arc Rand
# state (seed0/seed1, as getState/setState expose it) and
# the attack/airOnly/naval flags; GD ports arc Rand
# bit-exact (xorshift128+ nextLong, murmur-seeded state is
# the caller's, nextDouble/nextFloat normalization,
# nextLong(bound) rejection sampling, inclusive random
# ranges, chance via nextDouble) and returns the
# SpawnGroup descriptors in Java order plus the final
# Rand state and nextLong call count. Rand consumption
# order is Java order exactly, including the two species
# chance rolls before filtering, Structs.random consuming
# even for a single species row, and the tier chance roll
# only being consumed once curTier reaches 3.

static func _f32(v: float) -> float:
	return PackedFloat32Array([v])[0]


static func _ushr(x: int, n: int) -> int:
	if n == 1:
		return (x >> 1) & 9223372036854775807
	return (x >> n) & ((1 << (64 - n)) - 1)


static func _rand_next_long(r: Array) -> int:
	r[2] = int(r[2]) + 1
	var s1: int = r[0]
	var s0: int = r[1]
	r[0] = s0
	s1 ^= s1 << 23
	r[1] = s1 ^ s0 ^ _ushr(s1, 17) ^ _ushr(s0, 26)
	return int(r[1]) + s0


static func _rand_next_long_bounded(r: Array, n: int) -> int:
	while true:
		var bits: int = _ushr(_rand_next_long(r), 1)
		var value: int = bits % n
		if bits - value + (n - 1) >= 0:
			return value
	return 0


static func _rand_next_double(r: Array) -> float:
	return float(_ushr(_rand_next_long(r), 11)) * (1.0 / 9007199254740992.0)


static func _rand_next_float(r: Array) -> float:
	return _f32(float(_ushr(_rand_next_long(r), 40)) * (1.0 / 16777216.0))


static func _rand_chance(r: Array, chance: float) -> bool:
	return _rand_next_double(r) < chance


static func _rand_random_max(r: Array, max_value: int) -> int:
	return _rand_next_long_bounded(r, max_value + 1)


static func _rand_random_int(r: Array, min_value: int, max_value: int) -> int:
	if min_value >= max_value:
		return min_value
	return min_value + _rand_next_long_bounded(r, max_value - min_value + 1)


static func _rand_random_float(r: Array, min_value: float, max_value: float) -> float:
	return _f32(min_value + _f32(_f32(max_value - min_value) * _rand_next_float(r)))


static func _lerp_f32(from_value: float, to_value: float, progress: float) -> float:
	return _f32(from_value + _f32(_f32(to_value - from_value) * progress))


static func _create_progression(start: int, ctx: Dictionary) -> void:
	var r: Array = ctx["rand"]
	var out: Array = ctx["out"]
	var fspec: Array = ctx["fspec"]
	var difficulty: float = ctx["difficulty"]
	var shields_per_wave: float = ctx["shields_per_wave"]
	var scaling: Array = [1.0, 2.0, 3.0, 4.0, 5.0]
	var cur_species: Array = fspec[_rand_random_max(r, fspec.size() - 1)]
	var cur_tier: int = 0
	var i: int = start
	while i < 150:
		var f: int = i
		var next_wave: int = _rand_random_int(r, 8, 16) + int(_lerp_f32(5.0, 0.0, difficulty)) + cur_tier * 4
		var shield_amount: float = maxf(_f32(float(i - 30) * shields_per_wave), 0.0)
		var space: int = 1 if start == 0 else _rand_random_int(r, 1, 2)
		var ctier: int = cur_tier
		var main_scaling: float = _f32((_rand_random_float(r, 2.5, 5.0) if difficulty < 0.4 else _rand_random_float(r, 1.0, 4.0)) * float(scaling[ctier]))
		out.append(_group(cur_species[mini(cur_tier, cur_species.size() - 1)], f, 2147483647 if f + next_wave >= 150 else f + next_wave, space, 13, main_scaling, shield_amount, shields_per_wave, 1 if f == start else 6 / int(scaling[ctier]), null, null))
		var extra_end: int = f + next_wave + _rand_random_int(r, 6, 10)
		var extra_scaling: float = _rand_random_float(r, 2.0, 4.0)
		var extra_spacing: int = _rand_random_int(r, 2, 4)
		out.append(_group(cur_species[mini(cur_tier, cur_species.size() - 1)], f + next_wave - 1, extra_end, extra_spacing, 6, extra_scaling, _f32(shield_amount / 2.0), shields_per_wave, 3 / int(scaling[ctier]), null, null))
		i += next_wave + 1
		if cur_tier < 3 or (_rand_chance(r, 0.05) and difficulty > 0.8):
			cur_tier += 1
		cur_tier = mini(cur_tier, 3)
		if _rand_chance(r, 0.3):
			cur_species = fspec[_rand_random_max(r, fspec.size() - 1)]


static func source_waves_generate_full_state(difficulty_in: float, seed0: int, seed1: int, attack: bool, air_only: bool, naval: bool) -> Dictionary:
	var difficulty: float = _f32(difficulty_in)
	var r: Array = [seed0, seed1, 0]
	var species: Array = [
		["dagger", "mace", "fortress", "scepter", "reign"],
		["nova", "pulsar", "quasar", "vela", "corvus"],
		["crawler", "atrax", "spiroct", "arkyid", "toxopid"],
		["risso", "minke", "bryde", "sei", "omura"],
		["retusa", "oxynoe", "cyerce", "aegires", "navanax"],
		["flare", "horizon", "zenith", "quad" if _rand_chance(r, 0.5) else "antumbra", "quad" if _rand_chance(r, 0.1) else "eclipse"],
	]
	# First-of-row flags: only flare flies; risso/retusa rows
	# are water-move (naval after UnitType.init).
	var first_flying: Array = [false, false, false, false, false, true]
	var first_naval: Array = [false, false, false, true, true, false]
	if air_only:
		var kept: Array = []
		var kept_flying: Array = []
		var kept_naval: Array = []
		for idx in species.size():
			if first_flying[idx]:
				kept.append(species[idx])
				kept_flying.append(first_flying[idx])
				kept_naval.append(first_naval[idx])
		species = kept
		first_flying = kept_flying
		first_naval = kept_naval
	if naval:
		var kept2: Array = []
		for idx in species.size():
			if first_flying[idx] or first_naval[idx]:
				kept2.append(species[idx])
		species = kept2
	else:
		var kept3: Array = []
		for idx in species.size():
			if not first_naval[idx]:
				kept3.append(species[idx])
		species = kept3
	var out: Array = []
	var shields_per_wave: float = _f32(20.0 + _f32(difficulty * 30.0))
	var ctx: Dictionary = {"rand": r, "out": out, "fspec": species, "difficulty": difficulty, "shields_per_wave": shields_per_wave}
	_create_progression(0, ctx)
	var step: int = 5 + _rand_random_max(r, 5)
	while step <= 150:
		_create_progression(step, ctx)
		step += int(_f32(float(_rand_random_int(r, 15, 30)) * _lerp_f32(1.0, 0.5, difficulty)))
	var boss_wave: int = int(_f32(float(_rand_random_int(r, 50, 70)) * _lerp_f32(1.0, 0.5, difficulty)))
	var boss_spacing: int = int(_f32(float(_rand_random_int(r, 25, 40)) * _lerp_f32(1.0, 0.5, difficulty)))
	var boss_tier: int = 3 if difficulty < 0.6 else 4
	out.append(_group(species[_rand_random_max(r, species.size() - 1)][boss_tier], boss_wave, 2147483647, boss_spacing, 16, float(boss_spacing), 0.0, shields_per_wave, 1, "boss", null))
	var alt_type: String = species[_rand_random_max(r, species.size() - 1)][boss_tier]
	var alt_begin: int = boss_wave + _rand_random_int(r, 3, 5) * boss_spacing
	out.append(_group(alt_type, alt_begin, 2147483647, boss_spacing, 16, float(boss_spacing), 0.0, shields_per_wave, 1, "boss", null))
	var final_boss_start: int = 120 + _rand_random_max(r, 30)
	out.append(_group(species[_rand_random_max(r, species.size() - 1)][boss_tier], final_boss_start, 2147483647, boss_spacing / 2, 40, float(boss_spacing), 500.0, _f32(shields_per_wave * 4.0), 1, "boss", null))
	out.append(_group(species[_rand_random_max(r, species.size() - 1)][boss_tier], final_boss_start + 15, 2147483647, boss_spacing / 2, 40, float(boss_spacing), 500.0, _f32(shields_per_wave * 4.0), 1, "boss", null))
	if attack and difficulty >= 0.5:
		var amount: int = _rand_random_int(r, 1, 3 + int(_f32(difficulty * 2.0)))
		for n in amount:
			var wave: int = _rand_random_int(r, 3, 20)
			out.append(_group("mega", wave, wave, 1, 16, 2147483648.0, 0.0, 0.0, 1, null, null))
	var shift: int = maxi(int(_f32(_f32(difficulty * 14.0) - 5.0)), 0)
	for grp in out:
		grp["begin"] = int(grp["begin"]) - shift
		grp["end"] = int(grp["end"]) - shift
	return {"spawns": out, "species": species, "shift": shift, "boss_wave": boss_wave, "boss_spacing": boss_spacing, "seed0": r[0], "seed1": r[1], "rand_calls": r[2]}
