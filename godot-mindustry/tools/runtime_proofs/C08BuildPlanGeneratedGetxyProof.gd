extends Node

const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")

class XOnlyPlan:
	extends "res://src/generated/classes/mindustry/entities/units/BuildPlan.gd"
	var sentinel: float = 123.5
	var calls: int = 0
	var observed: int = 0
	func java_method_drawx_9(_args: Array = []) -> float:
		calls += 1
		observed = get_instance_id()
		return sentinel

class YOnlyPlan:
	extends "res://src/generated/classes/mindustry/entities/units/BuildPlan.gd"
	var sentinel: float = -456.25
	var calls: int = 0
	var observed: int = 0
	func java_method_drawy_10(_args: Array = []) -> float:
		calls += 1
		observed = get_instance_id()
		return sentinel

class DerivedBlock:
	extends "res://src/generated/classes/mindustry/world/Block.gd"
	pass

var _state_unchanged: bool = true

func _bits(value: float) -> int:
	var bytes := PackedByteArray()
	bytes.resize(4)
	bytes.encode_float(0, value)
	return bytes.decode_u32(0)

func _from_bits(value: int) -> float:
	var bytes := PackedByteArray()
	bytes.resize(4)
	bytes.encode_u32(0, value)
	return bytes.decode_float(0)

func _double_bytes(value: float) -> PackedByteArray:
	var bytes := PackedByteArray()
	bytes.resize(8)
	bytes.encode_double(0, value)
	return bytes

func _snapshot(plan: Variant) -> Dictionary:
	var snapshot: Dictionary = {}
	for field in plan.JAVA_FIELDS:
		var value: Variant = plan.get(field["name"])
		if typeof(value) == TYPE_FLOAT:
			snapshot[field["name"]] = _double_bytes(value)
		elif typeof(value) == TYPE_OBJECT:
			snapshot[field["name"]] = value.get_instance_id() if value != null else 0
		else:
			snapshot[field["name"]] = value
	if plan.block != null:
		snapshot["block_offset_bits64"] = _double_bytes(plan.block.offset)
	return snapshot

func _calls(plan: Variant) -> Array:
	var before := _snapshot(plan)
	var x: Variant = plan.java_method_getX_15()
	_state_unchanged = _state_unchanged and before == _snapshot(plan)
	var y: Variant = plan.java_method_getY_16()
	_state_unchanged = _state_unchanged and before == _snapshot(plan)
	return [x, y]

func _ready() -> void:
	_state_unchanged = true
	var block_script: Variant = load("res://src/generated/classes/mindustry/world/Block.gd")
	var plan_script: Variant = load("res://src/generated/classes/mindustry/entities/units/BuildPlan.gd")
	# RefCounted proof fixtures only: no Java Block(String name) ctor/init runs.
	var a: Variant = block_script.new()
	var b: Variant = block_script.new()
	var proof: Dictionary = {}
	for key in ["property_exists_float", "initial_zero_a", "initial_zero_b", "instances_distinct", "write_a_observed", "b_preserved_after_a", "write_b_observed", "a_preserved_after_b", "alias_same_receiver", "alias_mutation_observed", "derived_inherits_offset", "derived_mutation_observed", "base_preserved_after_derived", "fresh_zero_after_mutation", "java_ctor_metadata_preserved", "field_special_values_preserved", "axes_independent", "coordinate_mutations_observed", "offset_mutations_observed", "block_reference_swaps_observed", "distinct_plan_receivers", "distinct_block_receivers", "context_fields_ignored", "exact_zeroarg_float_abi", "receiver_state_unchanged"]:
		proof[key] = false
	for axis in ["x", "y"]:
		for row in ["null_normal", "offset_normal", "negative", "max", "min", "positive_wrap", "negative_wrap", "cancellation", "fractional_round", "nan", "positive_inf", "negative_inf", "signed_zero", "negative_subnormal"]:
			proof[axis + "_" + row] = false
	for property in a.get_property_list():
		if property["name"] == "offset":
			proof["property_exists_float"] = property["type"] == TYPE_FLOAT
	var methods: Dictionary = {}
	for method in plan_script.get_script_method_list():
		methods[method["name"]] = method
	var abi: bool = true
	for name in ["java_method_getX_15", "java_method_getY_16"]:
		var method: Dictionary = methods.get(name, {})
		# Godot reports a typed Array's [] default as null in method metadata.
		# Static tests pin []; the no-argument calls below verify actual dispatch.
		abi = abi and not method.is_empty() and method["return"]["type"] == TYPE_FLOAT and (method["flags"] & METHOD_FLAG_STATIC) == 0 and method["args"].size() == 1 and method["args"][0]["type"] == TYPE_ARRAY and method["default_args"] == [null]
	proof["exact_zeroarg_float_abi"] = abi
	if proof["property_exists_float"]:
		proof["initial_zero_a"] = _bits(a.offset) == 0
		proof["initial_zero_b"] = _bits(b.offset) == 0
		proof["instances_distinct"] = not is_same(a, b)
		a.offset = 1.5
		proof["write_a_observed"] = a.offset == 1.5
		proof["b_preserved_after_a"] = b.offset == 0.0
		b.offset = -2.25
		proof["write_b_observed"] = b.offset == -2.25
		proof["a_preserved_after_b"] = a.offset == 1.5
		var alias: Variant = a
		proof["alias_same_receiver"] = is_same(a, alias)
		alias.offset = 8.0
		proof["alias_mutation_observed"] = a.offset == 8.0 and b.offset == -2.25
		var derived: Variant = DerivedBlock.new()
		proof["derived_inherits_offset"] = _bits(derived.offset) == 0
		derived.offset = 3.5
		proof["derived_mutation_observed"] = derived.offset == 3.5
		proof["base_preserved_after_derived"] = a.offset == 8.0 and b.offset == -2.25
		var fresh: Variant = block_script.new()
		proof["fresh_zero_after_mutation"] = _bits(fresh.offset) == 0
		proof["java_ctor_metadata_preserved"] = block_script.JAVA_CONSTRUCTORS.size() == 1 and block_script.JAVA_CONSTRUCTORS[0]["parameters"] == [{"name": "name", "type": "String", "varargs": false}]
		var preserved: bool = true
		for value in [1.5, -2.25, 0.0, _from_bits(0x80000000), INF, -INF, NAN]:
			a.offset = value
			preserved = preserved and (is_nan(a.offset) if is_nan(value) else _double_bytes(a.offset) == _double_bytes(value))
		proof["field_special_values_preserved"] = preserved
	if proof["property_exists_float"] and abi:
		var plan: Variant = plan_script.new()
		plan.config = RefCounted.new()
		plan.progress = NAN
		plan.animScale = _from_bits(0x80000000)
		var rows: Array = [
			["null_normal", 3, null, 0x41c00000], ["offset_normal", 3, 4.0, 0x41e00000],
			["negative", -2, 0.5, 0xc1780000], ["max", 2147483647, null, 0xc1000000],
			["min", -2147483648, null, 0], ["positive_wrap", 268435456, null, 0xcf000000],
			["negative_wrap", -268435457, null, 0x4f000000], ["cancellation", 16777217, -134217728.0, 0],
			["fractional_round", 1, _from_bits(0x3dcccccd), 0x4101999a], ["nan", 1, NAN, -1],
			["positive_inf", -2, INF, 0x7f800000], ["negative_inf", 2, -INF, 0xff800000],
			["signed_zero", 0, _from_bits(0x80000000), 0], ["negative_subnormal", 0, _from_bits(0x80000001), 0x80000001]
		]
		for row in rows:
			plan.block = null if row[2] == null else a
			if plan.block != null:
				a.offset = row[2]
			plan.x = row[1]
			plan.y = -7
			var output: Array = _calls(plan)
			proof["x_" + row[0]] = typeof(output[0]) == TYPE_FLOAT and (is_nan(output[0]) if row[3] == -1 else output[0] == _from_bits(row[3]) and _bits(output[0]) == row[3])
			plan.x = 11
			plan.y = row[1]
			output = _calls(plan)
			proof["y_" + row[0]] = typeof(output[1]) == TYPE_FLOAT and (is_nan(output[1]) if row[3] == -1 else output[1] == _from_bits(row[3]) and _bits(output[1]) == row[3])
		a.offset = 4.0
		b.offset = 0.5
		plan.block = a
		plan.x = 3
		plan.y = -2
		proof["axes_independent"] = _calls(plan) == [28.0, -12.0]
		plan.x = 2147483647
		plan.y = 1
		proof["coordinate_mutations_observed"] = _calls(plan) == [-4.0, 12.0]
		plan.x = 3
		plan.y = -2
		a.offset = 0.5
		proof["offset_mutations_observed"] = _calls(plan) == [24.5, -15.5]
		a.offset = 4.0
		plan.block = b
		var swap_ok: bool = _calls(plan) == [24.5, -15.5]
		plan.block = null
		swap_ok = swap_ok and _calls(plan) == [24.0, -16.0]
		plan.block = a
		proof["block_reference_swaps_observed"] = swap_ok and _calls(plan) == [28.0, -12.0]
		var other: Variant = plan_script.new()
		other.x = 1
		other.y = 2
		other.block = b
		proof["distinct_plan_receivers"] = not is_same(plan, other) and _calls(other) == [8.5, 16.5] and _calls(plan) == [28.0, -12.0]
		var alias_plan: Variant = plan_script.new()
		alias_plan.block = a
		a.offset = 2.0
		proof["distinct_block_receivers"] = _calls(plan) == [26.0, -14.0] and _calls(alias_plan) == [2.0, 2.0] and _calls(other) == [8.5, 16.5] and b.offset == 0.5
		var context_ok: bool = true
		for context in [[true, false, 3], [false, true, -7]]:
			plan.breaking = context[0]
			plan.worldContext = context[1]
			plan.rotation = context[2]
			context_ok = context_ok and _calls(plan) == [26.0, -14.0]
		proof["context_fields_ignored"] = context_ok
		proof["receiver_state_unchanged"] = _state_unchanged
	var xp: Variant = XOnlyPlan.new()
	xp.y = 7
	var yp: Variant = YOnlyPlan.new()
	yp.x = -3
	var value_x: Variant = xp.java_method_getX_15()
	var value_y: Variant = yp.java_method_getY_16()
	proof["x_override_float_value"] = typeof(value_x) == TYPE_FLOAT and value_x == 123.5
	proof["y_override_float_value"] = typeof(value_y) == TYPE_FLOAT and value_y == -456.25
	proof["x_override_once_same_receiver"] = xp.calls == 1 and xp.observed == xp.get_instance_id()
	proof["y_override_once_same_receiver"] = yp.calls == 1 and yp.observed == yp.get_instance_id()
	proof["x_opposite_axis_inherited"] = xp.java_method_getY_16() == 56.0 and xp.calls == 1
	proof["y_opposite_axis_inherited"] = yp.java_method_getX_15() == -24.0 and yp.calls == 1
	xp.sentinel = -12.75
	yp.sentinel = 98.25
	proof["x_override_live_mutation"] = xp.java_method_getX_15() == -12.75 and xp.calls == 2
	proof["y_override_live_mutation"] = yp.java_method_getY_16() == 98.25 and yp.calls == 2
	var other_x: Variant = XOnlyPlan.new()
	var other_y: Variant = YOnlyPlan.new()
	proof["x_override_instances_independent"] = other_x.java_method_getX_15() == 123.5 and other_x.calls == 1 and xp.calls == 2 and other_x.observed == other_x.get_instance_id()
	proof["y_override_instances_independent"] = other_y.java_method_getY_16() == -456.25 and other_y.calls == 1 and yp.calls == 2 and other_y.observed == other_y.get_instance_id()
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BuildPlanGeneratedGetxyProof", proof)
	if DisplayServer.get_name() == "headless":
		get_tree().quit(proof_state.exit_code(proof))
