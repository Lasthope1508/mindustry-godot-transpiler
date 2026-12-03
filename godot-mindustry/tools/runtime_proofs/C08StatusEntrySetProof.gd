extends Node

const entry_state := preload("res://src/game/SourceStatusEntryState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var old_effect: Dictionary = {"marker": "old"}
	var effect: Dictionary = {"marker": "new", "values": [1, 2]}
	var extension: Dictionary = {"sentinel": 19}
	# Full source-valid ten-field receiver plus one extension. All eight
	# unassigned fields are nondefault so an accidental reset is observable.
	var frame: Dictionary = {
		"effect": old_effect, "time": 9.0, "damageTime": 7.25,
		"damageMultiplier": 2.0, "healthMultiplier": 3.0,
		"speedMultiplier": 4.0, "reloadMultiplier": 5.0,
		"buildSpeedMultiplier": 6.0, "dragMultiplier": 7.0,
		"armorOverride": 8.5, "extension": extension,
	}
	var alias: Dictionary = frame
	var returned: Dictionary = entry_state.source_status_entry_set_state(frame, effect, -2.5)["entry"]
	proof["returns_same_receiver_identity"] = is_same(returned, frame) and is_same(returned, alias)
	proof["alias_observes_two_assignments"] = is_same(alias["effect"], effect) and alias["time"] == -2.5
	proof["effect_reference_identity"] = is_same(frame["effect"], effect)
	proof["effect_not_mutated_by_set"] = effect == {"marker": "new", "values": [1, 2]}
	proof["negative_time_unchanged"] = returned["time"] == -2.5
	effect["values"].append(3)
	proof["effect_later_mutation_visible"] = alias["effect"]["values"] == [1, 2, 3] and is_same(alias["effect"], effect)
	var zero: Dictionary = entry_state.source_status_entry_set_state(frame, null, 0.0)["entry"]
	proof["zero_time_unchanged"] = zero["time"] == 0.0
	proof["null_effect_assignment"] = zero["effect"] == null and alias["effect"] == null
	var fraction: Dictionary = entry_state.source_status_entry_set_state(frame, effect, 0.375)["entry"]
	proof["fractional_time_unchanged"] = fraction["time"] == 0.375
	proof["repeated_calls_reuse_receiver"] = is_same(zero, frame) and is_same(fraction, frame) and is_same(fraction["effect"], effect) and alias["time"] == 0.375
	proof["preserves_damage_time"] = frame["damageTime"] == 7.25
	proof["preserves_six_nondefault_multipliers"] = frame["damageMultiplier"] == 2.0 and frame["healthMultiplier"] == 3.0 and frame["speedMultiplier"] == 4.0 and frame["reloadMultiplier"] == 5.0 and frame["buildSpeedMultiplier"] == 6.0 and frame["dragMultiplier"] == 7.0
	proof["preserves_nondefault_armor"] = frame["armorOverride"] == 8.5
	proof["preserves_extension_identity"] = is_same(frame["extension"], extension) and frame["extension"]["sentinel"] == 19
	proof["old_effect_unchanged"] = old_effect == {"marker": "old"}
	proof["no_receiver_fields_added_or_removed"] = frame.size() == 11 and frame.has("effect") and frame.has("time") and frame.has("damageTime") and frame.has("damageMultiplier") and frame.has("healthMultiplier") and frame.has("speedMultiplier") and frame.has("reloadMultiplier") and frame.has("buildSpeedMultiplier") and frame.has("dragMultiplier") and frame.has("armorOverride") and frame.has("extension")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08StatusEntrySetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
