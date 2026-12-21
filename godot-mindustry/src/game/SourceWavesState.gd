extends RefCounted
class_name SourceWavesState


# Waves family (N2683, batch C8-41, C8-32 SLOT-C1 -- Tier C).
# Waves.get() (Waves.java:17-256): the default spawn table,
# built lazily once and cached in the spawns field. All inputs
# are precomputed frame values -- no live game object is read.
# Waves.generate stays unported (arc Rand frame undecided).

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
