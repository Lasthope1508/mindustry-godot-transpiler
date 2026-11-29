extends Node

const spawn_state := preload("res://src/game/SourceWaveSpawnRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SpawnGroup.write(Json) (N2503):
	# SpawnGroup.write(Json) (SpawnGroup.java:112-128):
	#     public void write(Json json){
	#         if(type == null) type = UnitTypes.dagger;
	#         json.writeValue("type", type.name);
	#         if(begin != 0) json.writeValue("begin", begin);
	#         if(end != never) json.writeValue("end", end);
	#         if(spacing != 1) json.writeValue("spacing", spacing);
	#         if(max != 40) json.writeValue("max", max);
	#         if(unitScaling != never) json.writeValue("scaling", unitScaling);
	#         if(shields != 0) json.writeValue("shields", shields);
	#         if(shieldScaling != 0) json.writeValue("shieldScaling", shieldScaling);
	#         if(unitAmount != 1) json.writeValue("amount", unitAmount);
	#         if(effect != null) json.writeValue("effect", effect.name);
	#         if(spawn != -1) json.writeValue("spawn", spawn);
	#         if(payloads != null && payloads.any()) json.writeValue("payloads", payloads.map(u -> u.name).toArray(String.class));
	#         if(items != null && items.amount > 0) json.writeValue("items", items);
	#         if(team != null) json.writeValue("team", team.id);
	#     }
	# A SPARSE write: "type" is always present (a null type
	# is first assigned dagger, mutating the group), and
	# every other key appears only when its field differs
	# from the Java field default. Two keys are RENAMED:
	# unitScaling -> "scaling", unitAmount -> "amount".
	# The key order is fixed by the Java body. The proof
	# calls the pure function with synthetic group dicts
	# (no live tick, no wave state, no Json object).
	# Group dicts use the N2457 Dictionary model (camelCase
	# keys unitScaling / unitAmount; items is {"item",
	# "amount"} or null; payloads is an Array of UnitType
	# name strings or null) and team is a Dictionary
	# {"id": <int>} or null (the TileModuleProof
	# precedent). Missing keys fall back to the Java FIELD
	# defaults (end never, max 40, unitScaling never) --
	# NOT this file's SPAWN_GROUP_*_DEFAULT fill constants.

	# A default group (every field at its Java default)
	# writes only "type"; an empty dict (every key missing)
	# writes exactly the same -- the result carries the
	# one-key envelope {"write": ...}.
	var defaults: Dictionary = {
		"type": "dagger",
		"end": 2147483647,
		"begin": 0,
		"spacing": 1,
		"max": 40,
		"unitScaling": 2147483648.0,
		"shields": 0.0,
		"shieldScaling": 0.0,
		"unitAmount": 1,
		"spawn": -1,
		"payloads": null,
		"effect": null,
		"items": null,
		"team": null,
	}
	var empty: Dictionary = {}
	proof["write_defaults_only_type"] = (
		spawn_state.source_spawn_group_write_state(defaults).get("write") == {"type": "dagger"}
		and spawn_state.source_spawn_group_write_state(empty).get("write") == {"type": "dagger"}
		and spawn_state.source_spawn_group_write_state(defaults).size() == 1
		and spawn_state.source_spawn_group_write_state(defaults).has("write")
	)

	# TRAP: a null type is assigned dagger FIRST
	# (SpawnGroup.java:113) -- the mutation is ported:
	# GD writes "dagger" into the input Dictionary's
	# "type" key, so the caller's group sees it too.
	var null_type: Dictionary = {"type": null, "begin": 5}
	var null_type_written: Dictionary = spawn_state.source_spawn_group_write_state(null_type).get("write")
	proof["write_null_type_mutates_to_dagger"] = (
		null_type_written == {"type": "dagger", "begin": 5}
		and null_type["type"] == "dagger"
	)

	# A full group writes all 14 keys in Java body order,
	# with the renamed keys "scaling"/"amount" in place of
	# the field names, payloads as an Array of names,
	# items as the {"item", "amount"} shape, and team as
	# its id int.
	var full: Dictionary = {
		"type": "flare",
		"end": 10,
		"begin": 2,
		"spacing": 3,
		"max": 60,
		"unitScaling": 2.5,
		"shields": 100.0,
		"shieldScaling": 5.0,
		"unitAmount": 4,
		"spawn": 12345,
		"payloads": ["dagger", "flare"],
		"effect": "burning",
		"items": {"item": "copper", "amount": 10},
		"team": {"id": 2},
	}
	var written_full: Dictionary = spawn_state.source_spawn_group_write_state(full).get("write")
	proof["write_full_group_key_order"] = (
		written_full.keys() == ["type", "begin", "end", "spacing", "max", "scaling", "shields", "shieldScaling", "amount", "effect", "spawn", "payloads", "items", "team"]
		and written_full["type"] == "flare"
		and written_full["begin"] == 2
		and written_full["end"] == 10
		and written_full["spacing"] == 3
		and written_full["max"] == 60
		and written_full["scaling"] == 2.5
		and written_full["shields"] == 100.0
		and written_full["shieldScaling"] == 5.0
		and written_full["amount"] == 4
		and written_full["effect"] == "burning"
		and written_full["spawn"] == 12345
		and written_full["payloads"] == ["dagger", "flare"]
		and written_full["items"] == {"item": "copper", "amount": 10}
		and written_full["team"] == 2
	)

	# A sparse group omits every field at its Java
	# default -- including max = 40 and unitScaling =
	# never given EXPLICITLY, and a -0.0 shields (Java
	# -0.0f == 0 is true, so it is omitted exactly as
	# Java omits it). The negative zero is produced by
	# negating a variable at runtime (the N2492
	# precedent: a literal negative zero is not reliable
	# in this Godot build).
	var zero: float = 0.0
	var neg_zero: float = zero
	neg_zero = -neg_zero
	var sparse: Dictionary = {
		"type": "dagger",
		"begin": 5,
		"spacing": 2,
		"max": 40,
		"unitScaling": 2147483648.0,
		"shields": neg_zero,
	}
	var written_sparse: Dictionary = spawn_state.source_spawn_group_write_state(sparse).get("write")
	proof["write_sparse_omits_defaults"] = (
		written_sparse.keys() == ["type", "begin", "spacing"]
		and written_sparse["begin"] == 5
		and written_sparse["spacing"] == 2
		and not written_sparse.has("max")
		and not written_sparse.has("scaling")
		and not written_sparse.has("shields")
	)

	# The renamed keys: unitScaling is written as
	# "scaling" and unitAmount as "amount" -- the field
	# names never appear as keys.
	var renamed: Dictionary = {"type": "dagger", "unitScaling": 2.5, "unitAmount": 4}
	var written_renamed: Dictionary = spawn_state.source_spawn_group_write_state(renamed).get("write")
	proof["write_scaling_amount_renamed_keys"] = (
		written_renamed == {"type": "dagger", "scaling": 2.5, "amount": 4}
		and not written_renamed.has("unitScaling")
		and not written_renamed.has("unitAmount")
	)

	# Items are written only when non-null AND amount >
	# 0, as the {"item", "amount"} serializer shape; the
	# written items Dictionary is a SNAPSHOT -- writing
	# through it must not touch the input group.
	var items_zero: Dictionary = {"type": "dagger", "items": {"item": "copper", "amount": 0}}
	var written_items_zero: Dictionary = spawn_state.source_spawn_group_write_state(items_zero).get("write")
	var items_three: Dictionary = {"type": "dagger", "items": {"item": "copper", "amount": 3}}
	var written_items_three: Dictionary = spawn_state.source_spawn_group_write_state(items_three).get("write")
	written_items_three["items"]["amount"] = 99
	proof["write_items_amount_zero_omitted"] = (
		not written_items_zero.has("items")
		and written_items_three["items"] == {"item": "copper", "amount": 99}
		and items_three["items"]["amount"] == 3
	)

	# Payloads are written only when non-null AND
	# non-empty, as an Array of UnitType names; the
	# written Array is a SNAPSHOT -- appending through it
	# must not grow the input group's payloads.
	var payloads_empty: Dictionary = {"type": "dagger", "payloads": []}
	var written_payloads_empty: Dictionary = spawn_state.source_spawn_group_write_state(payloads_empty).get("write")
	var payloads_full: Dictionary = {"type": "dagger", "payloads": ["dagger", "flare"]}
	var written_payloads_full: Dictionary = spawn_state.source_spawn_group_write_state(payloads_full).get("write")
	written_payloads_full["payloads"].append("zenith")
	proof["write_payloads_empty_omitted"] = (
		not written_payloads_empty.has("payloads")
		and written_payloads_full["payloads"] == ["dagger", "flare", "zenith"]
		and payloads_full["payloads"] == ["dagger", "flare"]
	)

	# Team writes its id int (not the Team object) and
	# effect writes its name; both are omitted when null.
	var team_effect: Dictionary = {"type": "dagger", "team": {"id": 2}, "effect": "burning"}
	var written_team_effect: Dictionary = spawn_state.source_spawn_group_write_state(team_effect).get("write")
	var no_team_effect: Dictionary = {"type": "dagger", "team": null, "effect": null}
	var written_no_team_effect: Dictionary = spawn_state.source_spawn_group_write_state(no_team_effect).get("write")
	proof["write_team_id_effect_name"] = (
		written_team_effect == {"type": "dagger", "effect": "burning", "team": 2}
		and written_team_effect["team"] == 2
		and written_team_effect["effect"] == "burning"
		and not written_no_team_effect.has("team")
		and not written_no_team_effect.has("effect")
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C07SpawnGroupWriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
