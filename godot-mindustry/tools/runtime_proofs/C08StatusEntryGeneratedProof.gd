extends Node

const generated_entry := preload("res://src/generated/classes/mindustry/entities/units/StatusEntry.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")

class DerivedEntry:
	extends "res://src/generated/classes/mindustry/entities/units/StatusEntry.gd"
	pass


func _ready() -> void:
	var defaults: Dictionary = {"effect": null, "time": 0.0, "damageTime": 0.0, "damageMultiplier": 1.0, "healthMultiplier": 1.0, "speedMultiplier": 1.0, "reloadMultiplier": 1.0, "buildSpeedMultiplier": 1.0, "dragMultiplier": 1.0, "armorOverride": -1.0}
	var entry: Variant = generated_entry.new()
	var properties: Array = []
	for property in entry.get_property_list():
		properties.append(property["name"])
	var proof: Dictionary = {}
	proof["ten_source_properties"] = defaults.keys().all(func(key): return key in properties)
	for key in ["fresh_defaults", "source_value_types", "positive_zero_defaults", "independent_allocations", "set_returns_self", "alias_observes_assignments", "effect_identity", "effect_unchanged", "eight_fields_preserved", "metadata_preserved", "other_receiver_untouched", "repeated_set_same_receiver", "null_effect_assignment", "finite_time_unchanged", "positive_infinity", "negative_infinity", "nan_time", "negative_zero_time", "subclass_returns_actual_receiver"]:
		proof[key] = false
	if proof["ten_source_properties"]:
		proof["fresh_defaults"] = defaults.keys().all(func(key): return entry.get(key) == defaults[key])
		proof["source_value_types"] = defaults.keys().all(func(key): return typeof(entry.get(key)) == typeof(defaults[key]))
		proof["positive_zero_defaults"] = 1.0 / entry.time == INF and 1.0 / entry.damageTime == INF
		entry.damageTime = 7.5
		var other: Variant = generated_entry.new()
		proof["independent_allocations"] = other.damageTime == 0.0 and entry.damageTime == 7.5 and not is_same(entry, other)
		var untouched: Dictionary = {"damageTime": 7.5, "damageMultiplier": 2.0, "healthMultiplier": 3.0, "speedMultiplier": 4.0, "reloadMultiplier": 5.0, "buildSpeedMultiplier": 6.0, "dragMultiplier": 7.0, "armorOverride": 8.0}
		for key in untouched:
			entry.set(key, untouched[key])
		var sentinel: RefCounted = RefCounted.new()
		entry.set_meta("proof_sentinel", sentinel)
		# Opaque existing effect reference; StatusEffect construction is not claimed.
		var effect: RefCounted = RefCounted.new()
		effect.set_meta("proof_value", 42)
		var alias: Variant = entry
		var returned: Variant = entry.java_method_set_0([effect, -2.5])
		proof["set_returns_self"] = is_same(returned, entry)
		proof["alias_observes_assignments"] = is_same(alias.effect, effect) and alias.time == -2.5
		proof["effect_identity"] = is_same(entry.effect, effect)
		proof["effect_unchanged"] = effect.get_meta("proof_value") == 42
		var next_effect: RefCounted = RefCounted.new()
		proof["finite_time_unchanged"] = true
		proof["repeated_set_same_receiver"] = true
		for time in [-16777216.0, 0.0, 0.625]:
			returned = entry.java_method_set_0([next_effect, time])
			proof["finite_time_unchanged"] = proof["finite_time_unchanged"] and entry.time == time
			proof["repeated_set_same_receiver"] = proof["repeated_set_same_receiver"] and is_same(returned, entry) and is_same(entry.effect, next_effect)
		entry.java_method_set_0([null, INF])
		proof["null_effect_assignment"] = entry.effect == null
		proof["positive_infinity"] = entry.time == INF
		entry.java_method_set_0([effect, -INF])
		proof["negative_infinity"] = entry.time == -INF
		entry.java_method_set_0([effect, NAN])
		proof["nan_time"] = is_nan(entry.time)
		# Decode the source binary32 sign bit explicitly: Godot can intern
		# equal +/-zero constants in a function's aggregate constant pool.
		var negative_zero: float = PackedByteArray([0, 0, 0, 128]).decode_float(0)
		entry.java_method_set_0([effect, negative_zero])
		proof["negative_zero_time"] = entry.time == 0.0 and 1.0 / entry.time == -INF
		proof["eight_fields_preserved"] = untouched.keys().all(func(key): return entry.get(key) == untouched[key])
		proof["metadata_preserved"] = is_same(entry.get_meta("proof_sentinel"), sentinel)
		proof["other_receiver_untouched"] = defaults.keys().all(func(key): return other.get(key) == defaults[key])
		var derived: Variant = DerivedEntry.new()
		returned = derived.java_method_set_0([effect, 1.5])
		proof["subclass_returns_actual_receiver"] = is_same(returned, derived) and derived.time == 1.5 and is_same(derived.effect, effect) and derived.get_script() != generated_entry
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08StatusEntryGeneratedProof", proof)
	if DisplayServer.get_name() == "headless":
		get_tree().quit(proof_state.exit_code(proof))
