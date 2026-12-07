# N3017 proof-only numeric verification support; no gameplay implementation.
# Proof-only utility: no runtime implementation, method credit or new N.
extends Node

const base_path := "res://src/generated/classes/mindustry/logic/LVar.gd"
const derived_path := "res://tools/runtime_proofs/C08LVarNumericDerivedFixture.gd"
const hidden_path := "res://tools/runtime_proofs/C08LVarHiddenInvalidFixture.gd"
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const FLOAT_FIXED := "receiver_constructor_present seven_source_fields java_method_source_zeroargs return_abi binding_array_default instance_method_abi actual_float_type numeric_reads_preserve_all_seven original_invalid_preserves_all_seven object_reads_preserve_all_seven object_null_reads_preserve_all_seven direct_ignores_num_override direct_ignores_num_or_nan_override direct_no_virtual_sideeffects direct_derived_preserves_all_seven lexical_invalid_hidden_inf lexical_invalid_hidden_nan lexical_invalid_hidden_neg_inf lexical_invalid_hidden_preserves fresh_receivers_independent interleaved_current_field_reads constant_does_not_change_getter name_id_sync_time_preserved registry_valid one_headquarter_per_ssot"

func _bytes(value: float) -> PackedByteArray:
	var data := PackedByteArray()
	data.resize(8)
	data.encode_double(0, value)
	return data

func _f64(little_endian_hex: String) -> float:
	return little_endian_hex.hex_decode().decode_double(0)

func _same64(actual: Variant, expected: float) -> bool:
	return typeof(actual) == TYPE_FLOAT and _bytes(actual) == _bytes(expected)

func _float_match(actual: Variant, expected_hex: String, expected_f32_hex: String) -> bool:
	# FIRST compare original observed binary64 against independently pinned
	# widened expected. Never re-narrow observed double to derive expectation.
	if typeof(actual) != TYPE_FLOAT or _bytes(actual) != expected_hex.hex_decode():
		return false
	var expected_f32: PackedByteArray = expected_f32_hex.hex_decode()
	expected_f32.reverse()
	var observed_f32 := PackedByteArray()
	observed_f32.resize(4)
	observed_f32.encode_float(0, actual)
	return observed_f32 == expected_f32

func _snapshot(receiver: Variant) -> Dictionary:
	return {"name": receiver.name, "id": receiver.id, "isobj": receiver.isobj,
		"constant": receiver.constant, "objval": receiver.objval,
		"numval": _bytes(receiver.numval), "syncTime": receiver.syncTime}

func _preserved(before: Dictionary, receiver: Variant) -> bool:
	var after := _snapshot(receiver)
	return before == after and is_same(before["objval"], after["objval"])

func _object_contents(value: Variant) -> Variant:
	# A same-reference field snapshot cannot detect in-place container writes.
	# This is a proof-only independent witness, not receiver/gameplay state.
	if typeof(value) in [TYPE_ARRAY, TYPE_DICTIONARY]:
		return value.duplicate(true)
	return null

func _object_contents_preserved(value: Variant, before: Variant) -> bool:
	return value == before if typeof(value) in [TYPE_ARRAY, TYPE_DICTIONARY] else true

func _method_info(base: Variant, method_name: String) -> Dictionary:
	for method in base.get_script_method_list():
		if method["name"] == method_name:
			return method
	return {}

func _begin(flags: Array) -> Dictionary:
	var proof: Dictionary = {}
	for flag in flags:
		proof[flag] = false
	return proof

func _finish(proof_name: String, proof: Dictionary) -> void:
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof(proof_name, proof)
	if DisplayServer.get_name() == "headless":
		get_tree().quit(proof_state.exit_code(proof))

func _float_rows() -> Array:
	# From root lvar-numeric-oracle-review-20261207.json, 21 rational
	# oracle vectors + exact sign mirrors. Inputs/expected are independent
	# explicit IEEE754 binary64 little-endian bytes; expected32 is big-endian.
	return [
		["positive_zero","0000000000000000","0000000000000000","00000000"],
		["positive_zero_mirror","0000000000000080","0000000000000080","80000000"],
		["negative_zero","0000000000000080","0000000000000080","80000000"],
		["negative_zero_mirror","0000000000000000","0000000000000000","00000000"],
		["even_midpoint_1","000000100000f03f","000000000000f03f","3f800000"],
		["even_midpoint_1_mirror","000000100000f0bf","000000000000f0bf","bf800000"],
		["above_midpoint_1","010000100000f03f","000000200000f03f","3f800001"],
		["above_midpoint_1_mirror","010000100000f0bf","000000200000f0bf","bf800001"],
		["even_midpoint_2","000000300000f03f","000000400000f03f","3f800002"],
		["even_midpoint_2_mirror","000000300000f0bf","000000400000f0bf","bf800002"],
		["integer_low","0000001000007041","0000000000007041","4b800000"],
		["integer_low_mirror","00000010000070c1","00000000000070c1","cb800000"],
		["integer_high","0000003000007041","0000004000007041","4b800002"],
		["integer_high_mirror","00000030000070c1","00000040000070c1","cb800002"],
		["decimal","9a9999999999b93f","000000a09999b93f","3dcccccd"],
		["decimal_mirror","9a9999999999b9bf","000000a09999b9bf","bdcccccd"],
		["minimum_normal","0000000000001038","0000000000001038","00800000"],
		["minimum_normal_mirror","00000000000010b8","00000000000010b8","80800000"],
		["maximum_subnormal","000000c0ffff0f38","000000c0ffff0f38","007fffff"],
		["maximum_subnormal_mirror","000000c0ffff0fb8","000000c0ffff0fb8","807fffff"],
		["minimum_subnormal","000000000000a036","000000000000a036","00000001"],
		["minimum_subnormal_mirror","000000000000a0b6","000000000000a0b6","80000001"],
		["underflow_midpoint","0000000000009036","0000000000000000","00000000"],
		["underflow_midpoint_mirror","00000000000090b6","0000000000000080","80000000"],
		["negative_underflow_midpoint","00000000000090b6","0000000000000080","80000000"],
		["negative_underflow_midpoint_mirror","0000000000009036","0000000000000000","00000000"],
		["above_underflow_midpoint","0100000000009036","000000000000a036","00000001"],
		["above_underflow_midpoint_mirror","01000000000090b6","000000000000a0b6","80000001"],
		["subnormal_even_midpoint","000000000000a836","000000000000b036","00000002"],
		["subnormal_even_midpoint_mirror","000000000000a8b6","000000000000b0b6","80000002"],
		["finite_maximum","000000e0ffffef47","000000e0ffffef47","7f7fffff"],
		["finite_maximum_mirror","000000e0ffffefc7","000000e0ffffefc7","ff7fffff"],
		["below_overflow","ffffffefffffef47","000000e0ffffef47","7f7fffff"],
		["below_overflow_mirror","ffffffefffffefc7","000000e0ffffefc7","ff7fffff"],
		["overflow_midpoint","000000f0ffffef47","000000000000f07f","7f800000"],
		["overflow_midpoint_mirror","000000f0ffffefc7","000000000000f0ff","ff800000"],
		["above_overflow","010000f0ffffef47","000000000000f07f","7f800000"],
		["above_overflow_mirror","010000f0ffffefc7","000000000000f0ff","ff800000"],
		["finite_huge","9c7500883ce4377e","000000000000f07f","7f800000"],
		["finite_huge_mirror","9c7500883ce437fe","000000000000f0ff","ff800000"],
		["maximum_double","ffffffffffffef7f","000000000000f07f","7f800000"],
		["maximum_double_mirror","ffffffffffffefff","000000000000f0ff","ff800000"],
	]

func _fixed_abi(proof: Dictionary, base: Variant, method_name: String, return_type: int) -> void:
	proof["seven_source_fields"] = base.JAVA_FIELDS.map(func(field): return field["name"]) == ["name", "id", "isobj", "constant", "objval", "numval", "syncTime"]
	var method := _method_info(base, method_name)
	var source_name: String = method_name.trim_prefix("java_method_").rsplit("_", true, 1)[0]
	var source_matches: Array = base.JAVA_METHODS.filter(func(entry): return entry["name"] == source_name)
	proof["java_method_source_zeroargs"] = source_matches.size() == 1 and source_matches[0]["parameters"].is_empty()
	proof["return_abi"] = not method.is_empty() and method["return"]["type"] == return_type
	# N3015 native4.6.2 measured Array=[] reflected default as null, not [].
	# Pin the real emitted default declaration, one reflected default and
	# actual zeroargument calls below; do not assert an invented nested Array.
	var gd_return: String = "int" if return_type == TYPE_INT else "float"
	var declaration: String = "func %s(_args: Array = []) -> %s:" % [method_name, gd_return]
	proof["binding_array_default"] = not method.is_empty() and method["args"].size() == 1 and method["args"][0]["name"] == "_args" and method["args"][0]["type"] == TYPE_ARRAY and method["default_args"].size() == 1 and declaration in base.source_code
	proof["instance_method_abi"] = not method.is_empty() and (method["flags"] & METHOD_FLAG_STATIC) == 0

func _registry_flags(proof: Dictionary) -> void:
	var state := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state.get("one_headquarter_per_ssot", false)

func _float_proof(method_name: String, null_is_nan: bool, proof_name: String) -> void:
	var flags: Array = Array(FLOAT_FIXED.split(" "))
	for row in _float_rows():
		flags.append("numeric_" + row[0])
	for label in ["nan", "positive_inf", "negative_inf"]:
		flags.append("original_invalid_" + label)
	for i in 8:
		flags.append("nonnull_object_" + str(i))
	for i in 4:
		flags.append("null_object_stale_" + str(i))
	var proof := _begin(flags)
	var base: Variant = load(base_path)
	proof["receiver_constructor_present"] = not _method_info(base, "_init").is_empty()
	if not proof["receiver_constructor_present"]:
		_finish(proof_name, proof)
		return
	_fixed_abi(proof, base, method_name, TYPE_FLOAT)
	var a: Variant = base.new("float-proof", -2147483648, true)
	var b: Variant = base.new(null, 2147483647, false)
	var marker := RefCounted.new()
	a.syncTime = -9223372036854775807 - 1
	a.objval = marker
	var all_types: bool = true
	var numeric_preserved: bool = true
	for row in _float_rows():
		a.isobj = false
		a.numval = _f64(row[1])
		var before := _snapshot(a)
		var observed: Variant = a.call(method_name)
		all_types = all_types and typeof(observed) == TYPE_FLOAT
		proof["numeric_" + row[0]] = _float_match(observed, row[2], row[3])
		numeric_preserved = numeric_preserved and _preserved(before, a)
	proof["numeric_reads_preserve_all_seven"] = numeric_preserved
	var invalid_preserved: bool = true
	var invalids: Array = [["nan", NAN], ["positive_inf", INF], ["negative_inf", -INF]]
	for row in invalids:
		a.isobj = false
		a.numval = row[1]
		var before := _snapshot(a)
		var observed: Variant = a.call(method_name)
		all_types = all_types and typeof(observed) == TYPE_FLOAT
		proof["original_invalid_" + row[0]] = _same64(observed, 0.0)
		invalid_preserved = invalid_preserved and _preserved(before, a)
	proof["original_invalid_preserves_all_seven"] = invalid_preserved
	var objects: Array = [marker, false, 0, 0.0, "", [], {}, "nonnull"]
	var stale: Array = [NAN, INF, -INF, 1.0e300, -1.0e300, -0.0, 42.875, 0.1]
	var object_preserved: bool = true
	for i in objects.size():
		a.isobj = true
		a.objval = objects[i]
		a.numval = stale[i]
		var before := _snapshot(a)
		var contents_before: Variant = _object_contents(a.objval)
		var observed: Variant = a.call(method_name)
		all_types = all_types and typeof(observed) == TYPE_FLOAT
		proof["nonnull_object_" + str(i)] = _same64(observed, 1.0)
		object_preserved = object_preserved and _preserved(before, a) and _object_contents_preserved(a.objval, contents_before)
	# Keep the eight nullness/truthiness discriminants above. Additionally
	# witness nested nonempty data so clearing/replacing nested state is caught.
	for witness in [[["retained"], {"value": 7}], {"rows": [1, 2], "marker": marker}]:
		a.isobj = true
		a.objval = witness
		a.numval = NAN
		var before := _snapshot(a)
		var contents_before: Variant = _object_contents(a.objval)
		var observed: Variant = a.call(method_name)
		all_types = all_types and typeof(observed) == TYPE_FLOAT
		object_preserved = object_preserved and _same64(observed, 1.0) and _preserved(before, a) and _object_contents_preserved(a.objval, contents_before)
	proof["object_reads_preserve_all_seven"] = object_preserved
	var null_preserved: bool = true
	var null_stale: Array = [42.875, NAN, INF, -1.0e300]
	for i in null_stale.size():
		a.isobj = true
		a.objval = null
		a.numval = null_stale[i]
		var before := _snapshot(a)
		var observed: Variant = a.call(method_name)
		all_types = all_types and typeof(observed) == TYPE_FLOAT
		proof["null_object_stale_" + str(i)] = typeof(observed) == TYPE_FLOAT and is_nan(observed) if null_is_nan else _same64(observed, 0.0)
		null_preserved = null_preserved and _preserved(before, a)
	proof["object_null_reads_preserve_all_seven"] = null_preserved
	var derived: Variant = load(derived_path).new("derived", -7, true)
	derived.numval = 1.25
	derived.objval = marker
	derived.syncTime = 19
	derived.num_return = 42.875
	derived.num_or_nan_return = NAN
	var derived_before := _snapshot(derived)
	var derived_observed: Variant = derived.call(method_name)
	proof["direct_ignores_num_override"] = _same64(derived_observed, 1.25) and derived.num_calls == 0
	proof["direct_ignores_num_or_nan_override"] = _same64(derived_observed, 1.25) and derived.num_or_nan_calls == 0
	proof["direct_no_virtual_sideeffects"] = derived.syncTime == 19 and derived.receiver_ids.is_empty() and derived.argument_rows.is_empty()
	proof["direct_derived_preserves_all_seven"] = _preserved(derived_before, derived)
	var hidden: Variant = load(hidden_path).new("hidden")
	var hidden_preserved: bool = true
	for row in [["inf", INF], ["nan", NAN], ["neg_inf", -INF]]:
		hidden.isobj = false
		hidden.numval = row[1]
		hidden.objval = marker
		var before := _snapshot(hidden)
		proof["lexical_invalid_hidden_" + row[0]] = _same64(hidden.call(method_name), 0.0)
		hidden_preserved = hidden_preserved and _preserved(before, hidden)
	proof["lexical_invalid_hidden_preserves"] = hidden_preserved
	a.isobj = false
	a.objval = marker
	a.numval = 7.5
	b.numval = -3.25
	var a_before := _snapshot(a)
	var b_before := _snapshot(b)
	var result_a: Variant = a.call(method_name)
	var result_b: Variant = b.call(method_name)
	proof["fresh_receivers_independent"] = a != b and _same64(result_a, 7.5) and _same64(result_b, -3.25) and _preserved(a_before, a) and _preserved(b_before, b)
	a.numval = 1.25
	var first: Variant = a.call(method_name)
	a.isobj = true
	a.objval = marker
	var second: Variant = a.call(method_name)
	a.isobj = false
	a.numval = -2.5
	var third: Variant = a.call(method_name)
	proof["interleaved_current_field_reads"] = _same64(first, 1.25) and _same64(second, 1.0) and _same64(third, -2.5)
	a.constant = false
	var nonconstant: Variant = a.call(method_name)
	a.constant = true
	proof["constant_does_not_change_getter"] = _same64(nonconstant, -2.5) and _same64(a.call(method_name), -2.5)
	proof["name_id_sync_time_preserved"] = a.name == "float-proof" and a.id == -2147483648 and a.syncTime == -9223372036854775807 - 1 and b.name == null and b.id == 2147483647 and b.syncTime == 0
	proof["actual_float_type"] = all_types
	_registry_flags(proof)
	_finish(proof_name, proof)

func _same_int(actual: Variant, expected: int) -> bool:
	return typeof(actual) == TYPE_INT and actual == expected

func _int_rows() -> Array:
	# Exact binary64 inputs: native diagnostics showed decimal parser rounding
	# near integer boundaries (including lost negative-zero sign). The oracle
	# byte inputs avoid that transport distortion; expected results unchanged.
	# [case, original double, base-num -> cast expectation, derived-num cast]
	# Base num sanitizes nonfinite numeric state to zero; overridden num
	# legitimately returns nonfinite source doubles and cast then saturates.
	return [
		["positive_zero", _f64("0000000000000000"), 0, 0],
		["negative_zero", _f64("0000000000000080"), 0, 0],
		["below_one", _f64("ffffffffffffef3f"), 0, 0],
		["above_negative_one", _f64("ffffffffffffefbf"), 0, 0],
		["below_two", _f64("ffffffffffffff3f"), 1, 1],
		["above_negative_two", _f64("ffffffffffffffbf"), -1, -1],
		["positive_fraction", _f64("0000000000704540"), 42, 42],
		["negative_fraction", _f64("00000000007045c0"), -42, -42],
		["no_f32_narrowing", _f64("0000001000007041"), 16777217, 16777217],
		["negative_no_f32_narrowing", _f64("00000010000070c1"), -16777217, -16777217],
		["below_intmax", _f64("ffffbfffffffdf41"), 2147483646, 2147483646],
		["exact_intmax", _f64("0000c0ffffffdf41"), 2147483647, 2147483647],
		["fraction_over_intmax", _f64("ffffffffffffdf41"), 2147483647, 2147483647],
		["positive_saturation", _f64("000000000000e041"), 2147483647, 2147483647],
		["above_intmin", _f64("ffffffffffffdfc1"), -2147483647, -2147483647],
		["exact_intmin", _f64("000000000000e0c1"), -2147483648, -2147483648],
		["negative_saturation", _f64("000010000000e0c1"), -2147483648, -2147483648],
		["huge_finite", _f64("9c7500883ce4377e"), 2147483647, 2147483647],
		["negative_huge_finite", _f64("9c7500883ce437fe"), -2147483648, -2147483648],
		["maximum_double", _f64("ffffffffffffef7f"), 2147483647, 2147483647],
		["negative_maximum_double", _f64("ffffffffffffefff"), -2147483648, -2147483648],
		["nan", _f64("000000000000f87f"), 0, 0],
		["positive_inf", _f64("000000000000f07f"), 0, 2147483647],
		["negative_inf", _f64("000000000000f0ff"), 0, -2147483648],
	]

func _int_proof(proof_name: String) -> void:
	const method_name := "java_method_numi_9"
	const fixed_flags := "receiver_constructor_present seven_source_fields java_method_source_zeroargs return_abi binding_array_default instance_method_abi actual_int_type base_preserves_all_seven object_reads_preserve_all_seven object_null_reads_preserve_all_seven derived_virtual_num_exactly_once derived_same_receiver derived_zero_source_arguments derived_observable_sideeffect_once derived_preserves_other_six derived_ignores_num_or_nan_override derived_uses_override_not_public_fields lexical_base_num_invalid_zero fresh_receivers_independent interleaved_current_field_reads constant_does_not_block_virtual_num name_id_sync_time_preserved registry_valid one_headquarter_per_ssot"
	var flags: Array = Array(fixed_flags.split(" "))
	for row in _int_rows():
		flags.append("base_" + row[0])
		flags.append("derived_" + row[0])
	for i in 8:
		flags.append("nonnull_object_" + str(i))
	for i in 4:
		flags.append("null_object_stale_" + str(i))
	var proof := _begin(flags)
	var base: Variant = load(base_path)
	proof["receiver_constructor_present"] = not _method_info(base, "_init").is_empty()
	if not proof["receiver_constructor_present"]:
		_finish(proof_name, proof)
		return
	_fixed_abi(proof, base, method_name, TYPE_INT)
	var a: Variant = base.new("int-proof", -2147483648, true)
	var b: Variant = base.new(null, 2147483647, false)
	var marker := RefCounted.new()
	a.syncTime = -9223372036854775807 - 1
	a.objval = marker
	var all_ints: bool = true
	var base_preserved: bool = true
	for row in _int_rows():
		a.isobj = false
		a.numval = row[1]
		var before := _snapshot(a)
		var observed: Variant = a.call(method_name)
		all_ints = all_ints and typeof(observed) == TYPE_INT
		proof["base_" + row[0]] = _same_int(observed, row[2])
		base_preserved = base_preserved and _preserved(before, a)
	proof["base_preserves_all_seven"] = base_preserved
	var objects: Array = [marker, false, 0, 0.0, "", [], {}, "nonnull"]
	var stale: Array = [NAN, INF, -INF, 1.0e300, -1.0e300, -0.0, 42.875, 0.1]
	var object_preserved: bool = true
	for i in objects.size():
		a.isobj = true
		a.objval = objects[i]
		a.numval = stale[i]
		var before := _snapshot(a)
		var contents_before: Variant = _object_contents(a.objval)
		var observed: Variant = a.call(method_name)
		all_ints = all_ints and typeof(observed) == TYPE_INT
		proof["nonnull_object_" + str(i)] = _same_int(observed, 1)
		object_preserved = object_preserved and _preserved(before, a) and _object_contents_preserved(a.objval, contents_before)
	for witness in [[["retained"], {"value": 7}], {"rows": [1, 2], "marker": marker}]:
		a.isobj = true
		a.objval = witness
		a.numval = NAN
		var before := _snapshot(a)
		var contents_before: Variant = _object_contents(a.objval)
		var observed: Variant = a.call(method_name)
		all_ints = all_ints and typeof(observed) == TYPE_INT
		object_preserved = object_preserved and _same_int(observed, 1) and _preserved(before, a) and _object_contents_preserved(a.objval, contents_before)
	proof["object_reads_preserve_all_seven"] = object_preserved
	var null_preserved: bool = true
	var null_stale: Array = [42.875, NAN, INF, -1.0e300]
	for i in null_stale.size():
		a.isobj = true
		a.objval = null
		a.numval = null_stale[i]
		var before := _snapshot(a)
		var observed: Variant = a.call(method_name)
		all_ints = all_ints and typeof(observed) == TYPE_INT
		proof["null_object_stale_" + str(i)] = _same_int(observed, 0)
		null_preserved = null_preserved and _preserved(before, a)
	proof["object_null_reads_preserve_all_seven"] = null_preserved
	var derived: Variant = load(derived_path).new("derived", -7, true)
	derived.isobj = true
	derived.objval = null
	derived.numval = -777.25
	derived.syncTime = 19
	derived.num_or_nan_return = -111.0
	var exactly_once: bool = true
	var same_receiver: bool = true
	var zero_args: bool = true
	var sideeffect_once: bool = true
	var other_six: bool = true
	for row in _int_rows():
		derived.num_return = row[1]
		var before := _snapshot(derived)
		var count_before: int = derived.num_calls
		var rows_before: int = derived.argument_rows.size()
		var ids_before: int = derived.receiver_ids.size()
		var observed: Variant = derived.call(method_name)
		all_ints = all_ints and typeof(observed) == TYPE_INT
		proof["derived_" + row[0]] = _same_int(observed, row[3])
		exactly_once = exactly_once and derived.num_calls == count_before + 1
		same_receiver = same_receiver and derived.receiver_ids.size() == ids_before + 1
		if derived.receiver_ids.size() == ids_before + 1:
			same_receiver = same_receiver and derived.receiver_ids[-1] == derived.get_instance_id()
		zero_args = zero_args and derived.argument_rows.size() == rows_before + 1
		if derived.argument_rows.size() == rows_before + 1:
			zero_args = zero_args and derived.argument_rows[-1] == []
		sideeffect_once = sideeffect_once and derived.syncTime == before["syncTime"] + 1
		var expected_after: Dictionary = before.duplicate()
		expected_after["syncTime"] = before["syncTime"] + 1
		other_six = other_six and _preserved(expected_after, derived)
	proof["derived_virtual_num_exactly_once"] = exactly_once
	proof["derived_same_receiver"] = same_receiver
	proof["derived_zero_source_arguments"] = zero_args
	proof["derived_observable_sideeffect_once"] = sideeffect_once
	proof["derived_preserves_other_six"] = other_six
	proof["derived_ignores_num_or_nan_override"] = derived.num_or_nan_calls == 0
	derived.num_return = 42.875
	derived.numval = -777.25
	var discriminant: Variant = derived.call(method_name)
	proof["derived_uses_override_not_public_fields"] = _same_int(discriminant, 42) and derived.isobj and derived.objval == null and derived.numval == -777.25
	var hidden: Variant = load(hidden_path).new("hidden")
	var lexical_ok: bool = true
	for value in [NAN, INF, -INF]:
		hidden.isobj = false
		hidden.numval = value
		var before := _snapshot(hidden)
		lexical_ok = lexical_ok and _same_int(hidden.call(method_name), 0) and _preserved(before, hidden)
	proof["lexical_base_num_invalid_zero"] = lexical_ok
	a.isobj = false
	a.objval = marker
	a.numval = 7.75
	b.numval = -3.25
	var a_before := _snapshot(a)
	var b_before := _snapshot(b)
	proof["fresh_receivers_independent"] = a != b and _same_int(a.call(method_name), 7) and _same_int(b.call(method_name), -3) and _preserved(a_before, a) and _preserved(b_before, b)
	a.numval = 1.75
	var first: Variant = a.call(method_name)
	a.isobj = true
	a.objval = marker
	var second: Variant = a.call(method_name)
	a.isobj = false
	a.numval = -2.5
	var third: Variant = a.call(method_name)
	proof["interleaved_current_field_reads"] = _same_int(first, 1) and _same_int(second, 1) and _same_int(third, -2)
	derived.constant = true
	derived.num_return = 9.25
	var constant_before: int = derived.num_calls
	var constant_sync_before: int = derived.syncTime
	proof["constant_does_not_block_virtual_num"] = _same_int(derived.call(method_name), 9) and derived.num_calls == constant_before + 1 and derived.syncTime == constant_sync_before + 1
	proof["name_id_sync_time_preserved"] = a.name == "int-proof" and a.id == -2147483648 and a.syncTime == -9223372036854775807 - 1 and b.name == null and b.id == 2147483647 and b.syncTime == 0
	proof["actual_int_type"] = all_ints
	_registry_flags(proof)
	_finish(proof_name, proof)
