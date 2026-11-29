extends Node

const spawn_state := preload("res://src/game/SourceWaveSpawnRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SpawnGroup.copy() (N2498):
	# SpawnGroup.copy() (SpawnGroup.java:173-179):
	#     public SpawnGroup copy(){
	#         try{
	#             return (SpawnGroup)clone();
	#         }catch(CloneNotSupportedException how){
	#             throw new RuntimeException("If you see this, what did you even do?", how);
	#         }
	#     }
	# Object.clone() on a class that implements Cloneable
	# is a SHALLOW copy: all 14 fields are copied, but
	# the reference fields (type, effect, items, payloads,
	# team) are SHARED with the original, not deep-copied.
	# GD builds a fresh top-level Dictionary from the same
	# nested values, which is exactly that. The catch
	# branch is dead code in practice (the class implements
	# Cloneable, so clone() never throws). The proof calls
	# the pure function with synthetic group dicts (no live
	# tick, no wave state). Group dicts use the N2457
	# Dictionary model (camelCase keys unitScaling /
	# unitAmount; items is {"item", "amount"} or null).
	# The equality/hash/toString keys run before the
	# mutation keys below, so the shared nested values are
	# still pristine when they are compared.

	# A full group copies all 14 fields, including spawn /
	# payloads / team, which equals/hashCode/toString
	# ignore. A sparse group (only type/end given) still
	# copies with every missing key filled from the
	# SPAWN_GROUP_*_DEFAULT constants (the N2457/N2496
	# missing-key model).
	var full: Dictionary = {
		"type": "dagger",
		"end": 10,
		"begin": 2,
		"spacing": 3,
		"max": 40,
		"unitScaling": 2.5,
		"shields": 100.0,
		"shieldScaling": 5.0,
		"unitAmount": 4,
		"spawn": 12345,
		"payloads": ["dagger", "flare"],
		"effect": "burning",
		"items": {"item": "copper", "amount": 10},
		"team": "sharded",
	}
	var copied: Dictionary = spawn_state.source_spawn_group_copy_state(full).get("copy")
	var sparse: Dictionary = {"type": "dagger", "end": 10}
	var sparse_copy: Dictionary = spawn_state.source_spawn_group_copy_state(sparse).get("copy")
	proof["copy_all_fourteen_fields"] = (
		copied.size() == 14
		and copied["type"] == "dagger"
		and copied["end"] == 10
		and copied["begin"] == 2
		and copied["spacing"] == 3
		and copied["max"] == 40
		and copied["unitScaling"] == 2.5
		and copied["shields"] == 100.0
		and copied["shieldScaling"] == 5.0
		and copied["unitAmount"] == 4
		and copied["spawn"] == 12345
		and copied["payloads"] == ["dagger", "flare"]
		and copied["effect"] == "burning"
		and copied["items"] == {"item": "copper", "amount": 10}
		and copied["team"] == "sharded"
		and sparse_copy.size() == 14
		and sparse_copy["begin"] == 0
		and sparse_copy["spacing"] == 1
		and sparse_copy["max"] == 60
		and sparse_copy["unitScaling"] == 1.0
		and sparse_copy["shields"] == 0.0
		and sparse_copy["shieldScaling"] == 0.0
		and sparse_copy["unitAmount"] == 1
		and sparse_copy["spawn"] == -1
		and sparse_copy["payloads"] == null
		and sparse_copy["effect"] == null
		and sparse_copy["items"] == null
		and sparse_copy["team"] == null
	)

	# The copy equals the original per N2457 (equals
	# compares 11 fields; spawn/payloads/team are not
	# among them, so they cannot break the equality).
	proof["copy_equals_original"] = spawn_state.source_spawn_group_equals_state(full, copied).get("equals") == true

	# The copy hashes identically per N2496 when fed the
	# same precomputed identity hashes for type/effect/
	# items -- all 11 hashed fields are preserved.
	proof["copy_hash_matches"] = spawn_state.source_spawn_group_hash_code_state(full, 123456789, 111111111, 987654321).get("hash_code") == spawn_state.source_spawn_group_hash_code_state(copied, 123456789, 111111111, 987654321).get("hash_code")

	# The copy prints identically per N2492 -- all 9
	# printed fields are preserved.
	proof["copy_to_string_matches"] = spawn_state.source_spawn_group_to_string_state(full["type"], full["end"], full["begin"], full["spacing"], full["max"], full["unitScaling"], full["unitAmount"], full["effect"], full["items"]).get("to_string") == spawn_state.source_spawn_group_to_string_state(copied["type"], copied["end"], copied["begin"], copied["spacing"], copied["max"], copied["unitScaling"], copied["unitAmount"], copied["effect"], copied["items"]).get("to_string")

	# The result carries exactly the one envelope key.
	var one_key_result: Dictionary = spawn_state.source_spawn_group_copy_state(full)
	proof["copy_returns_only_one_key"] = one_key_result.size() == 1 and one_key_result.has("copy")

	# TRAP: the copy is a FRESH top-level Dictionary --
	# writing a top-level scalar through it must not
	# touch the original.
	var top_copy: Dictionary = spawn_state.source_spawn_group_copy_state(full).get("copy")
	top_copy["unitAmount"] = 99
	top_copy["spawn"] = -1
	proof["copy_top_level_independent"] = full["unitAmount"] == 4 and full["spawn"] == 12345

	# TRAP (shallow copy): the nested items Dictionary is
	# the SAME reference -- writing through the copy
	# mutates the original, exactly as Java clone()
	# shares reference fields.
	var items_copy: Dictionary = spawn_state.source_spawn_group_copy_state(full).get("copy")
	items_copy["items"]["amount"] = 99
	proof["copy_shares_nested_items"] = full["items"]["amount"] == 99

	# TRAP (shallow copy): the payloads Array is the SAME
	# reference -- appending through the copy grows the
	# original's payloads.
	var payloads_copy: Dictionary = spawn_state.source_spawn_group_copy_state(full).get("copy")
	payloads_copy["payloads"].append("zenith")
	proof["copy_shares_payloads"] = full["payloads"].size() == 3 and full["payloads"][2] == "zenith"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C07SpawnGroupCopyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
