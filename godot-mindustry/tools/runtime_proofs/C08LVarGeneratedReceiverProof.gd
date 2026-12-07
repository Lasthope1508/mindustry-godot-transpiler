extends Node

const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")
const base_path := "res://src/generated/classes/mindustry/logic/LVar.gd"
const class_runtime := preload("res://src/game/SourceGeneratedClassRuntime.gd")
const flag_names := "receiver_constructor_present constructors_exact_defaults constructors_explicit_values nullable_name no_noarg_constructor final_name_metadata seven_source_fields fresh_instances_independent constructor_abi getter_abi setter_abi static_invalid_abi object_reference_identity object_null_mode stale_object_ignored false_like_nonnull setconst_nonconstant setconst_constant setconst_preserves_constant setobj_constant_noop setnum_constant_noop setbool_constant_noop finite_roundtrip signed_zero subnormal binary64_not_binary32 invalid_static invalid_setnum_stale_numeric numeric_invalid_zero numeric_invalid_bool object_null_nan object_nonnull_one threshold_binary64_neighbors getters_preserve_all_fields setters_preserve_unrelated independent_mutations setbool_virtual_same_receiver setbool_virtual_exactly_once setbool_virtual_arguments setbool_override_no_base_mutation static_binding_ignores_hidden_static mixed_transition_sequence sync_time_int64 id_int32_extremes inspection_constructor_required_name inspection_method_bridge registry_valid one_headquarter_per_ssot matches"

func _bytes(value: float) -> PackedByteArray:
	var data := PackedByteArray()
	data.resize(8)
	data.encode_double(0, value)
	return data

func _same(a: float, b: float) -> bool:
	return _bytes(a) == _bytes(b)

func _snapshot(receiver: Variant) -> Dictionary:
	return {"name": receiver.name, "id": receiver.id, "isobj": receiver.isobj,
		"constant": receiver.constant, "objval": receiver.objval,
		"numval": _bytes(receiver.numval), "syncTime": receiver.syncTime}

func _unchanged_except(before: Dictionary, after: Dictionary, changed: Array) -> bool:
	for field in before:
		if field not in changed and before[field] != after[field]:
			return false
	return true

func _finish(proof: Dictionary) -> void:
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LVarGeneratedReceiverProof", proof)
	if DisplayServer.get_name() == "headless":
		get_tree().quit(proof_state.exit_code(proof))

func _ready() -> void:
	var proof: Dictionary = {}
	for flag in flag_names.split(" "):
		proof[flag] = false
	var base: Variant = load(base_path)
	var constructors: Array = base.get_script_method_list().filter(func(method): return method["name"] == "_init")
	proof["receiver_constructor_present"] = constructors.size() == 1
	# RED on the real old generated stub must be data, not an invalid-constructor
	# script error. Every behavior assertion below is retained for GREEN.
	if not proof["receiver_constructor_present"]:
		_finish(proof)
		return
	var a: Variant = base.new("a")
	var b: Variant = base.new("b", 17)
	var c: Variant = base.new("c", -2147483648, true)
	var n: Variant = base.new(null, 2147483647, false)
	proof["constructors_exact_defaults"] = _snapshot(a) == {"name": "a", "id": -1, "isobj": false, "constant": false, "objval": null, "numval": _bytes(0.0), "syncTime": 0}
	proof["constructors_explicit_values"] = b.id == 17 and not b.constant and c.name == "c" and c.id == -2147483648 and c.constant
	proof["nullable_name"] = n.name == null
	proof["id_int32_extremes"] = c.id == -2147483648 and n.id == 2147483647
	var ctor: Dictionary = constructors[0]
	proof["no_noarg_constructor"] = ctor["args"].size() == 3 and ctor["default_args"] == [-1, false]
	proof["constructor_abi"] = ctor["args"].map(func(arg): return arg["name"]) == ["name", "id", "constant"] and base.JAVA_CONSTRUCTORS.size() == 3 and base.JAVA_CONSTRUCTORS[0]["parameters"].size() == 1
	proof["seven_source_fields"] = base.JAVA_FIELDS.map(func(field): return field["name"]) == ["name", "id", "isobj", "constant", "objval", "numval", "syncTime"]
	proof["final_name_metadata"] = "final" in base.JAVA_FIELDS[0]["modifiers"]
	proof["fresh_instances_independent"] = a != b and b != c and a != n and b.numval == 0.0 and not b.isobj
	var getter_types: Dictionary = {"obj": TYPE_NIL, "bool": TYPE_BOOL, "num": TYPE_FLOAT, "numOrNan": TYPE_FLOAT}
	proof["getter_abi"] = true
	proof["setter_abi"] = true
	var setter_names: Array = ["setbool", "setnum", "setobj", "setconst"]
	for method in base.get_script_method_list():
		var wrapper: String = method["name"]
		for key in getter_types:
			if wrapper.begins_with("java_method_" + key + "_"):
				proof["getter_abi"] = proof["getter_abi"] and method["return"]["type"] == getter_types[key]
		for key in setter_names:
			if wrapper.begins_with("java_method_" + key + "_"):
				proof["setter_abi"] = proof["setter_abi"] and method["return"]["type"] == TYPE_NIL
	proof["static_invalid_abi"] = false
	for method in base.get_script_method_list():
		if method["name"] == "java_method_invalid_15":
			proof["static_invalid_abi"] = method["return"]["type"] == TYPE_BOOL and (method["flags"] & METHOD_FLAG_STATIC) != 0
	a.syncTime = 9223372036854775807
	proof["sync_time_int64"] = a.syncTime == 9223372036854775807
	a.numval = -37.25
	var marker := RefCounted.new()
	var before := _snapshot(a)
	a.java_method_setobj_12([marker])
	proof["object_reference_identity"] = a.isobj and is_same(a.java_method_obj_1(), marker) and is_same(a.objval, marker)
	var preserved: bool = _unchanged_except(before, _snapshot(a), ["isobj", "objval"])
	a.java_method_setobj_12([null])
	proof["object_null_mode"] = a.isobj and a.java_method_obj_1() == null and a.numval == -37.25
	a.objval = marker
	a.isobj = false
	proof["stale_object_ignored"] = a.java_method_obj_1() == null and is_same(a.objval, marker)
	proof["false_like_nonnull"] = true
	for object_value in [false, 0, 0.0, "", [], {}]:
		a.java_method_setobj_12([object_value])
		proof["false_like_nonnull"] = proof["false_like_nonnull"] and a.java_method_bool_3() and a.java_method_num_4() == 1.0 and a.java_method_numOrNan_5() == 1.0
	a.java_method_setconst_13([marker])
	proof["setconst_nonconstant"] = a.isobj and is_same(a.objval, marker) and a.numval == -37.25
	c.numval = -99.5
	c.syncTime = -9223372036854775807 - 1
	c.java_method_setconst_13([marker])
	proof["setconst_constant"] = c.isobj and is_same(c.objval, marker) and c.numval == -99.5
	proof["setconst_preserves_constant"] = c.constant and not a.constant
	before = _snapshot(c)
	c.java_method_setobj_12([null])
	proof["setobj_constant_noop"] = before == _snapshot(c)
	proof["setnum_constant_noop"] = true
	for value in [42.0, NAN, INF, -INF, -0.0]:
		c.java_method_setnum_11([value])
		proof["setnum_constant_noop"] = proof["setnum_constant_noop"] and before == _snapshot(c)
	c.java_method_setbool_10([true])
	c.java_method_setbool_10([false])
	proof["setbool_constant_noop"] = before == _snapshot(c)
	var subnormal: float = "0100000000000000".hex_decode().decode_double(0)
	var finite: Array = [0.0, -0.0, 1.0, -3.25, 1.0000000000000002, 1.7976931348623157e308, subnormal, -subnormal]
	proof["finite_roundtrip"] = true
	for value in finite:
		before = _snapshot(a)
		a.java_method_setnum_11([value])
		proof["finite_roundtrip"] = proof["finite_roundtrip"] and not a.isobj and a.objval == null and _same(a.numval, value) and _same(a.java_method_num_4(), value) and _same(a.java_method_numOrNan_5(), value)
		preserved = preserved and _unchanged_except(before, _snapshot(a), ["numval", "objval", "isobj"])
	a.java_method_setnum_11([-0.0])
	proof["signed_zero"] = _same(a.java_method_num_4(), -0.0) and _same(a.java_method_numOrNan_5(), -0.0)
	a.java_method_setnum_11([subnormal])
	proof["subnormal"] = _same(a.numval, subnormal) and a.numval > 0.0
	a.java_method_setnum_11([1.0000000000000002])
	proof["binary64_not_binary32"] = _same(a.numval, 1.0000000000000002) and a.numval != 1.0
	proof["invalid_static"] = true
	for value in finite:
		proof["invalid_static"] = proof["invalid_static"] and not base.java_method_invalid_15([value])
	proof["invalid_setnum_stale_numeric"] = true
	proof["numeric_invalid_zero"] = true
	proof["numeric_invalid_bool"] = true
	for value in [NAN, INF, -INF]:
		proof["invalid_static"] = proof["invalid_static"] and base.java_method_invalid_15([value])
		a.java_method_setnum_11([91.125])
		a.java_method_setobj_12([marker])
		before = _snapshot(a)
		a.java_method_setnum_11([value])
		proof["invalid_setnum_stale_numeric"] = proof["invalid_setnum_stale_numeric"] and a.isobj and a.objval == null and _same(a.numval, 91.125)
		preserved = preserved and _unchanged_except(before, _snapshot(a), ["objval", "isobj"])
		a.isobj = false
		a.numval = value
		proof["numeric_invalid_zero"] = proof["numeric_invalid_zero"] and _same(a.java_method_num_4(), 0.0) and _same(a.java_method_numOrNan_5(), 0.0)
		proof["numeric_invalid_bool"] = proof["numeric_invalid_bool"] and a.java_method_bool_3() == not is_nan(value)
	a.java_method_setobj_12([null])
	proof["object_null_nan"] = is_nan(a.java_method_numOrNan_5()) and a.java_method_num_4() == 0.0 and not a.java_method_bool_3()
	a.java_method_setobj_12([marker])
	proof["object_nonnull_one"] = a.java_method_num_4() == 1.0 and a.java_method_numOrNan_5() == 1.0 and a.java_method_bool_3()
	proof["threshold_binary64_neighbors"] = true
	for row in [[0.000009999999999999999, false], [0.00001, true], [0.000010000000000000003, true], [-0.000009999999999999999, false], [-0.00001, true], [-0.000010000000000000003, true]]:
		a.java_method_setnum_11([row[0]])
		proof["threshold_binary64_neighbors"] = proof["threshold_binary64_neighbors"] and a.java_method_bool_3() == row[1]
	proof["getters_preserve_all_fields"] = true
	for mode in [false, true]:
		for object_value in [null, marker, false]:
			for value in finite + [NAN, INF, -INF]:
				a.isobj = mode
				a.objval = object_value
				a.numval = value
				before = _snapshot(a)
				a.java_method_obj_1()
				a.java_method_bool_3()
				a.java_method_num_4()
				a.java_method_numOrNan_5()
				proof["getters_preserve_all_fields"] = proof["getters_preserve_all_fields"] and before == _snapshot(a)
	proof["setters_preserve_unrelated"] = preserved
	proof["independent_mutations"] = b.numval == 0.0 and b.objval == null and not b.isobj and b.syncTime == 0 and before != _snapshot(b)
	var derived: Variant = load("res://tools/runtime_proofs/C08LVarVirtualSetnumFixture.gd").new("derived", 123, true)
	before = _snapshot(derived)
	derived.java_method_setbool_10([true])
	derived.java_method_setbool_10([false])
	proof["setbool_virtual_same_receiver"] = derived.receivers == [derived.get_instance_id(), derived.get_instance_id()]
	proof["setbool_virtual_exactly_once"] = derived.calls.size() == 2
	proof["setbool_virtual_arguments"] = derived.calls == [[1.0], [0.0]]
	proof["setbool_override_no_base_mutation"] = before == _snapshot(derived)
	var hidden: Variant = load("res://tools/runtime_proofs/C08LVarHiddenInvalidFixture.gd").new("hidden")
	hidden.numval = INF
	var static_ok: bool = hidden.java_method_num_4() == 0.0 and hidden.java_method_numOrNan_5() == 0.0
	hidden.numval = 73.5
	hidden.java_method_setnum_11([INF])
	proof["static_binding_ignores_hidden_static"] = static_ok and hidden.isobj and hidden.objval == null and hidden.numval == 73.5
	a.java_method_setnum_11([3.5])
	a.java_method_setobj_12([marker])
	a.java_method_setbool_10([false])
	var transition_ok: bool = not a.isobj and a.objval == null and _same(a.numval, 0.0)
	a.java_method_setbool_10([true])
	transition_ok = transition_ok and not a.isobj and a.numval == 1.0
	a.java_method_setconst_13([null])
	proof["mixed_transition_sequence"] = transition_ok and a.isobj and a.numval == 1.0 and is_nan(a.java_method_numOrNan_5()) and not a.constant
	var entry := {"java_package": "mindustry.logic", "java_name": "LVar", "gdscript_path": base_path}
	var loaded := class_runtime.load_all_classes([entry])
	var selected := class_runtime.load_selected_classes(["LVar"], [entry])
	var loaded_var: Variant = loaded["instances"].get("mindustry.logic.LVar")
	var selected_var: Variant = selected["instances"].get("LVar")
	proof["inspection_constructor_required_name"] = loaded["load_failures"].is_empty() and loaded["instance_failures"].is_empty() and selected["load_failures"].is_empty() and selected["instance_failures"].is_empty() and loaded_var != null and selected_var != null and loaded_var.name == null and selected_var.name == null and loaded_var.id == -1 and not loaded_var.constant and loaded_var != selected_var
	proof["inspection_method_bridge"] = class_runtime.call_java_method(base_path, "java_method_num_4", []) == 0.0
	var state := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state.get("one_headquarter_per_ssot", false)
	# matches must not count its own initial false value.
	proof["matches"] = true
	_finish(proof)
