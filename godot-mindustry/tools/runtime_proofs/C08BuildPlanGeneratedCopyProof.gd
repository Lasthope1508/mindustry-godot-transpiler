extends Node

const generated_plan := preload("res://src/generated/classes/mindustry/entities/units/BuildPlan.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")

class DerivedPlan:
	extends "res://src/generated/classes/mindustry/entities/units/BuildPlan.gd"
	pass


func _ready() -> void:
	var defaults: Dictionary = {"x": 0, "y": 0, "rotation": 0, "block": null, "breaking": false, "config": null, "progress": 0.0, "initialized": false, "stuck": false, "cachedValid": false, "worldContext": true, "animScale": 0.0}
	var plan: Variant = generated_plan.new()
	var properties: Array = []
	for property in plan.get_property_list():
		properties.append(property["name"])
	var proof: Dictionary = {}
	proof["twelve_source_properties"] = defaults.keys().all(func(key): return key in properties)
	var flags: Array = ["fresh_defaults", "source_value_types", "independent_allocations", "copy_is_new_base_object", "nine_fields_copied", "opaque_block_identity", "config_identity", "omitted_fields_fresh", "source_unchanged", "scalar_edits_independent", "nested_config_shared", "repeat_copy_new_objects", "null_references_preserved", "subclass_copy_allocates_base", "rotation_not_normalized"]
	for flag in flags:
		proof[flag] = false
	if proof["twelve_source_properties"]:
		proof["fresh_defaults"] = defaults.keys().all(func(key): return plan.get(key) == defaults[key])
		proof["source_value_types"] = defaults.keys().all(func(key): return typeof(plan.get(key)) == typeof(defaults[key]))
		var fresh: Variant = generated_plan.new()
		fresh.x = 91
		proof["independent_allocations"] = plan.x == 0 and fresh.x == 91 and not is_same(plan, fresh)
		var block: RefCounted = RefCounted.new()
		var config: Dictionary = {"nested": []}
		var values: Dictionary = {"x": -2147483648, "y": 2147483647, "rotation": -17, "block": block, "breaking": true, "config": config, "progress": 0.625, "initialized": true, "animScale": -0.25}
		for key in values:
			plan.set(key, values[key])
		plan.stuck = true
		plan.cachedValid = true
		plan.worldContext = false
		var copy: Variant = plan.java_method_copy_6()
		if copy is RefCounted:
			proof["copy_is_new_base_object"] = not is_same(copy, plan) and copy.get_script() == generated_plan
			proof["nine_fields_copied"] = values.keys().all(func(key): return copy.get(key) == values[key])
			proof["opaque_block_identity"] = is_same(copy.block, block)
			proof["config_identity"] = is_same(copy.config, config)
			proof["omitted_fields_fresh"] = not copy.stuck and not copy.cachedValid and copy.worldContext
			proof["rotation_not_normalized"] = copy.rotation == -17
			proof["source_unchanged"] = values.keys().all(func(key): return plan.get(key) == values[key]) and plan.stuck and plan.cachedValid and not plan.worldContext
			copy.x = 42
			copy.progress = 0.0
			proof["scalar_edits_independent"] = plan.x == -2147483648 and plan.progress == 0.625
			copy.config["nested"].append(7)
			proof["nested_config_shared"] = plan.config["nested"] == [7] and config["nested"] == [7]
			var repeated: Variant = plan.java_method_copy_6()
			proof["repeat_copy_new_objects"] = repeated is RefCounted and not is_same(repeated, copy) and not is_same(repeated, plan) and repeated.x == plan.x
		var empty_copy: Variant = generated_plan.new().java_method_copy_6()
		proof["null_references_preserved"] = empty_copy is RefCounted and empty_copy.block == null and empty_copy.config == null and defaults.keys().all(func(key): return empty_copy.get(key) == defaults[key])
		var derived: Variant = DerivedPlan.new()
		derived.x = 23
		var base_copy: Variant = derived.java_method_copy_6()
		proof["subclass_copy_allocates_base"] = base_copy is RefCounted and base_copy.get_script() == generated_plan and derived.get_script() != generated_plan and base_copy.x == 23
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BuildPlanGeneratedCopyProof", proof)
	if DisplayServer.get_name() == "headless":
		get_tree().quit(proof_state.exit_code(proof))
