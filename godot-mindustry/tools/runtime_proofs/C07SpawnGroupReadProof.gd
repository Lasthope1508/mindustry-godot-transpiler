extends Node

const spawn_state := preload("res://src/game/SourceWaveSpawnRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SpawnGroup.read(Json, JsonValue) (N2504):
	# SpawnGroup.read(Json, JsonValue) (SpawnGroup.java:131-156):
	#     public void read(Json json, JsonValue data){
	#         String tname = data.getString("type", "dagger");
	#         type = content.unit(LegacyIO.unitMap.get(tname, tname));
	#         if(type == null || type.internal) type = UnitTypes.dagger;
	#         begin = data.getInt("begin", 0);
	#         end = data.getInt("end", never);
	#         spacing = data.getInt("spacing", 1);
	#         max = data.getInt("max", 40);
	#         unitScaling = data.getFloat("scaling", never);
	#         shields = data.getFloat("shields", 0);
	#         shieldScaling = data.getFloat("shieldScaling", 0);
	#         unitAmount = data.getInt("amount", 1);
	#         spawn = data.getInt("spawn", -1);
	#         if(data.has("payloads")) payloads = Seq.with(json.readValue(String[].class, data.get("payloads"))).map(content::unit).removeAll(t -> t == null);
	#         if(data.has("items")) items = json.readValue(ItemStack.class, data.get("items"));
	#         if(data.has("team")) team = Team.get(data.getInt("team"));
	#         //old boss effect ID
	#         if(data.has("effect") && data.get("effect").isNumber() && data.getInt("effect", -1) == 8){
	#             effect = StatusEffects.boss;
	#         }else{
	#             effect = content.statusEffect(data.has("effect") && data.get("effect").isString() ? data.getString("effect", "none") : "none");
	#         }
	#     }
	# A CONDITIONAL mutator: the unconditional fields are
	# always overwritten from the data dict (with the Java
	# field defaults when a key is missing), while payloads /
	# items / team are only overwritten when their key is
	# present. The content lookups are precomputed inputs
	# (resolved_type + resolved_type_internal, resolved_effect,
	# mapped_payloads, items_value, team_value) -- the proof
	# calls the mutator with synthetic group/data dicts (no
	# live tick, no wave state, no Json object). Group dicts
	# use the N2457 Dictionary model (camelCase keys
	# unitScaling / unitAmount; items is {"item", "amount"}
	# or null; payloads is an Array of UnitType name strings
	# or null) and team is a Dictionary {"id": <int>} or
	# null (the TileModuleProof precedent). Missing keys fall
	# back to the Java FIELD defaults (end never, max 40,
	# unitScaling never) -- NOT this file's
	# SPAWN_GROUP_*_DEFAULT fill constants (the N2503 trap).

	# A default group (every field at its Java default),
	# used as the group a read starts from.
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

	# TRAP: a null lookup OR an internal type falls back to
	# dagger (SpawnGroup.java:135); a missing "type" key
	# defaults to "dagger" before the lookup (:132), so the
	# caller resolves the lookup for "dagger" in that case.
	var null_lookup: Dictionary = defaults.duplicate()
	spawn_state.source_spawn_group_read_state(null_lookup, {"type": "unknown-unit"}, null, false, null, [], null, null)
	var internal_type: Dictionary = defaults.duplicate()
	spawn_state.source_spawn_group_read_state(internal_type, {"type": "flare"}, "flare", true, null, [], null, null)
	var missing_type: Dictionary = defaults.duplicate()
	spawn_state.source_spawn_group_read_state(missing_type, {}, "dagger", false, null, [], null, null)
	proof["read_type_dagger_fallback"] = (
		null_lookup["type"] == "dagger"
		and internal_type["type"] == "dagger"
		and missing_type["type"] == "dagger"
	)

	# A valid, non-internal lookup keeps its type.
	var valid_type: Dictionary = defaults.duplicate()
	spawn_state.source_spawn_group_read_state(valid_type, {"type": "flare"}, "flare", false, null, [], null, null)
	proof["read_type_valid_lookup"] = valid_type["type"] == "flare"

	# A full data dict sets all 9 unconditional fields --
	# note the RENAMED keys "scaling" (unitScaling) and
	# "amount" (unitAmount) -- while an empty data dict
	# reads every Java field default (mirroring exactly the
	# sparse conditions of write, N2503).
	var full_group: Dictionary = defaults.duplicate()
	var full_data: Dictionary = {
		"type": "flare",
		"begin": 2,
		"end": 10,
		"spacing": 3,
		"max": 60,
		"scaling": 2.5,
		"shields": 100.0,
		"shieldScaling": 5.0,
		"amount": 4,
		"effect": "burning",
		"spawn": 12345,
		"payloads": ["dagger", "flare"],
		"items": {"item": "copper", "amount": 10},
		"team": 2,
	}
	spawn_state.source_spawn_group_read_state(full_group, full_data, "flare", false, "burning", ["dagger", "flare"], {"item": "copper", "amount": 10}, {"id": 2})
	var empty_group: Dictionary = {
		"type": "flare",
		"end": 5,
		"begin": 9,
		"spacing": 7,
		"max": 3,
		"unitScaling": 1.5,
		"shields": 50.0,
		"shieldScaling": 2.0,
		"unitAmount": 8,
		"spawn": 42,
		"payloads": null,
		"effect": "burning",
		"items": null,
		"team": null,
	}
	spawn_state.source_spawn_group_read_state(empty_group, {}, "dagger", false, null, [], null, null)
	proof["read_unconditional_defaults"] = (
		full_group["type"] == "flare"
		and full_group["begin"] == 2
		and full_group["end"] == 10
		and full_group["spacing"] == 3
		and full_group["max"] == 60
		and full_group["unitScaling"] == 2.5
		and full_group["shields"] == 100.0
		and full_group["shieldScaling"] == 5.0
		and full_group["unitAmount"] == 4
		and full_group["spawn"] == 12345
		and full_group["effect"] == "burning"
		and empty_group == defaults
	)

	# The conditional fields (payloads/items/team) are only
	# overwritten when their key is present in the data --
	# when absent they keep their previous value, even
	# though every unconditional field is reset to its
	# default by the same call.
	var absent_group: Dictionary = {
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
		"payloads": ["poly"],
		"effect": null,
		"items": {"item": "lead", "amount": 5},
		"team": {"id": 7},
	}
	spawn_state.source_spawn_group_read_state(absent_group, {"begin": 5}, "dagger", false, null, [], null, null)
	var present_group: Dictionary = defaults.duplicate()
	var items_value: Dictionary = {"item": "copper", "amount": 3}
	spawn_state.source_spawn_group_read_state(present_group, {"payloads": ["dagger", "flare"], "items": {"item": "copper", "amount": 3}, "team": 2}, "dagger", false, null, ["dagger", "flare"], items_value, {"id": 2})
	present_group["items"]["amount"] = 99
	proof["read_conditional_fields_only_when_present"] = (
		absent_group["payloads"] == ["poly"]
		and absent_group["items"] == {"item": "lead", "amount": 5}
		and absent_group["team"] == {"id": 7}
		and absent_group["begin"] == 5
		and present_group["payloads"] == ["dagger", "flare"]
		and present_group["items"] == {"item": "copper", "amount": 99}
		and items_value["amount"] == 3
		and present_group["team"] == {"id": 2}
	)

	# Payloads are mapped through content::unit and nulls
	# are REMOVED by read itself (:145) -- the mapped Array
	# still carries the nulls when it arrives, and the stored
	# Array is a fresh one: appending through the group must
	# not grow the mapped input.
	var mapped: Array = ["dagger", null, "flare", null]
	var nulls_group: Dictionary = defaults.duplicate()
	spawn_state.source_spawn_group_read_state(nulls_group, {"payloads": ["dagger", "unknown", "flare", "missing"]}, "dagger", false, null, mapped, null, null)
	nulls_group["payloads"].append("zenith")
	proof["read_payloads_removes_nulls"] = (
		nulls_group["payloads"] == ["dagger", "flare", "zenith"]
		and mapped == ["dagger", null, "flare", null]
	)

	# The legacy boss effect: a numeric "effect" equal to 8
	# means StatusEffects.boss -- the name "boss" -- with NO
	# lookup (the resolved_effect input is ignored, even a
	# decoy value); a numeric 8.0 float counts too (Java
	# getInt truncates), while any other number falls
	# through to the "none" lookup.
	var boss_int: Dictionary = defaults.duplicate()
	spawn_state.source_spawn_group_read_state(boss_int, {"effect": 8}, "dagger", false, "burning", [], null, null)
	var boss_float: Dictionary = defaults.duplicate()
	spawn_state.source_spawn_group_read_state(boss_float, {"effect": 8.0}, "dagger", false, "burning", [], null, null)
	var not_boss: Dictionary = defaults.duplicate()
	spawn_state.source_spawn_group_read_state(not_boss, {"effect": 5}, "dagger", false, null, [], null, null)
	proof["read_boss_effect_numeric_eight"] = (
		boss_int["effect"] == "boss"
		and boss_float["effect"] == "boss"
		and not_boss["effect"] == null
	)

	# Otherwise the effect comes from the precomputed
	# content.statusEffect lookup of the string effect, or
	# of "none" when the effect is absent or not a string:
	# a string "8" is NOT the legacy ID (isNumber is
	# false), so it goes through the lookup too.
	var string_effect: Dictionary = defaults.duplicate()
	spawn_state.source_spawn_group_read_state(string_effect, {"effect": "burning"}, "dagger", false, "burning", [], null, null)
	var missing_effect: Dictionary = defaults.duplicate()
	spawn_state.source_spawn_group_read_state(missing_effect, {}, "dagger", false, null, [], null, null)
	var string_eight: Dictionary = defaults.duplicate()
	spawn_state.source_spawn_group_read_state(string_eight, {"effect": "8"}, "dagger", false, null, [], null, null)
	proof["read_effect_string_and_missing"] = (
		string_effect["effect"] == "burning"
		and missing_effect["effect"] == null
		and string_eight["effect"] == null
	)

	# The result is the one-key envelope {"read": group}
	# over the SAME group Dictionary: the input group is
	# mutated in place (Java mutates `this`), so writing
	# through the envelope's dict is visible in the group.
	var alias_group: Dictionary = defaults.duplicate()
	var read_result: Dictionary = spawn_state.source_spawn_group_read_state(alias_group, {"begin": 5}, "dagger", false, null, [], null, null)
	read_result["read"]["begin"] = 999
	proof["read_returns_envelope_and_mutates_input"] = (
		read_result.size() == 1
		and read_result.has("read")
		and read_result["read"]["begin"] == 999
		and alias_group["begin"] == 999
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C07SpawnGroupReadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
