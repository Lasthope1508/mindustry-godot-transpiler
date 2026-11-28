extends Node

const spawn_state := preload("res://src/game/SourceWaveSpawnRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SpawnGroup.hashCode() (N2496):
	# SpawnGroup.hashCode() (SpawnGroup.java:193-195):
	#     @Override
	#     public int hashCode(){
	#         return Arrays.hashCode(new Object[]{type, end, begin,
	#             spacing, max, unitScaling, shields, shieldScaling,
	#             unitAmount, effect, items});
	#     }
	# Java Arrays.hashCode: result = 1, then result = 31 *
	# result + (e == null ? 0 : e.hashCode()) per element, in
	# exactly the 11-field order above, with 32-bit signed
	# wraparound. The 8 primitive elements hash exactly (int
	# is itself; float is Float.hashCode = floatToIntBits).
	# The 3 object elements (type, effect, items) have NO
	# hashCode override in Java, so their element hash is the
	# JVM identity hash, which arrives here as a precomputed
	# input (null input = null object = 0 contribution).
	# Expected values below were computed with an
	# independent Python model of the Java formula
	# (struct float32 bits + int32 wraparound). The proof
	# calls the pure function with synthetic group dicts
	# (no live tick, no wave state). Group dicts use the
	# N2457 Dictionary model (camelCase keys unitScaling /
	# unitAmount; items is {"item", "amount"} or null).

	# A full group hashes to the exact Java int32 value.
	# end is `never` (Integer.MAX_VALUE) as an int and
	# unitScaling is `never` as a float32 (2.1474836E9),
	# so this case also exercises the 31 * result int32
	# wraparound and the float32 narrowing.
	var full: Dictionary = {
		"type": "dagger",
		"end": 2147483647,
		"begin": 2,
		"spacing": 3,
		"max": 40,
		"unitScaling": 2147483648.0,
		"shields": 100.0,
		"shieldScaling": 5.0,
		"unitAmount": 4,
		"effect": "burning",
		"items": {"item": "copper", "amount": 10},
		"spawn": -1,
		"payloads": null,
		"team": null,
	}
	proof["hash_code_full_group"] = spawn_state.source_spawn_group_hash_code_state(full, 123456789, 111111111, 987654321).get("hash_code") == -1771792726

	# TRAP: a null object contributes 0, not a hash of its
	# name -- type/effect/items all null hash the same as
	# a group with no objects at all.
	var base: Dictionary = {
		"type": "dagger",
		"end": 10,
		"begin": 2,
		"spacing": 3,
		"max": 40,
		"unitScaling": 2.5,
		"shields": 100.0,
		"shieldScaling": 5.0,
		"unitAmount": 4,
		"effect": null,
		"items": {"item": "copper", "amount": 10},
		"spawn": -1,
		"payloads": null,
		"team": null,
	}
	proof["hash_code_all_null_objects"] = spawn_state.source_spawn_group_hash_code_state(base, null, null, null).get("hash_code") == 616416864

	# TRAP: Float.hashCode distinguishes -0.0f from 0.0f
	# (floatToIntBits: 0x80000000 vs 0x00000000) -- GD
	# `==` says 0.0 == -0.0, so this key forces the
	# float32 bit-pattern path. The negative zero is
	# produced by negating a variable at runtime: in this
	# Godot build a script's float zero constants all
	# take the sign of the first zero constant in the
	# file, so a literal negative zero is not reliable
	# here (the N2492 precedent).
	var zero: float = 0.0
	var neg_zero: float = zero
	neg_zero = -neg_zero
	var pos_zero_group: Dictionary = base.duplicate(true)
	pos_zero_group["unitScaling"] = zero
	var neg_zero_group: Dictionary = base.duplicate(true)
	neg_zero_group["unitScaling"] = neg_zero
	proof["hash_code_negative_zero_differs"] = spawn_state.source_spawn_group_hash_code_state(pos_zero_group, 123456789, null, null).get("hash_code") == 2086665525 and spawn_state.source_spawn_group_hash_code_state(neg_zero_group, 123456789, null, null).get("hash_code") == -60818123

	# TRAP: Float.floatToIntBits canonicalizes every NaN
	# to 0x7fc00000 (2143289344), whatever NaN bit pattern
	# the runtime produced.
	var nan_group: Dictionary = base.duplicate(true)
	nan_group["unitScaling"] = NAN
	proof["hash_code_nan_scaling"] = spawn_state.source_spawn_group_hash_code_state(nan_group, 123456789, null, null).get("hash_code") == -727712459

	# TRAP: shields/shieldScaling ARE hashed here although
	# toString (N2492) does not print them -- changing
	# shields alone changes the hash.
	var shields_zero: Dictionary = base.duplicate(true)
	shields_zero["shields"] = 0.0
	proof["hash_code_shields_included"] = spawn_state.source_spawn_group_hash_code_state(base, 123456789, null, null).get("hash_code") == 1346370869 and spawn_state.source_spawn_group_hash_code_state(shields_zero, 123456789, null, null).get("hash_code") == -1317536459

	# TRAP (upstream wart, kept as-is): equals (N2457)
	# compares type/effect by content NAME while hashCode
	# uses identity -- two groups with identical names
	# are equal per N2457 but hash differently when their
	# identity hashes differ. GD must not "fix" this.
	proof["hash_code_identity_not_name"] = spawn_state.source_spawn_group_hash_code_state(base, 123456789, null, null).get("hash_code") == 1346370869 and spawn_state.source_spawn_group_hash_code_state(base, 555555555, null, null).get("hash_code") == -2037587581 and spawn_state.source_spawn_group_equals_state(base, base.duplicate(true)).get("equals") == true

	# TRAP: spawn/payloads/team are NOT among the 11
	# hashed fields (same uncompared set as equals) --
	# groups differing only in them hash identically.
	var uncompared: Dictionary = base.duplicate(true)
	uncompared["spawn"] = 12345
	uncompared["payloads"] = ["dagger"]
	uncompared["team"] = "sharded"
	proof["hash_code_uncompared_fields_ignored"] = spawn_state.source_spawn_group_hash_code_state(uncompared, null, null, null).get("hash_code") == 616416864

	# The result carries exactly the one envelope key.
	var one_key_result: Dictionary = spawn_state.source_spawn_group_hash_code_state(base, 123456789, null, null)
	proof["hash_code_returns_only_one_key"] = one_key_result.size() == 1 and one_key_result.has("hash_code")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C07SpawnGroupHashCodeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
