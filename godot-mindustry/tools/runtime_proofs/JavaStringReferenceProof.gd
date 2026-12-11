extends RefCounted

const Completion = preload("res://src/runtime/JavaCompletion.gd")
const Failure = preload("res://src/runtime/JavaInfrastructureFailure.gd")
const StringRef = preload("res://src/runtime/java_references/StringReference.gd")
const IntegerRef = preload("res://src/runtime/java_references/IntegerReference.gd")
const ObjectRef = preload("res://src/runtime/JavaObjectReference.gd")

const CONSTRUCTOR := "java.lang.String.<init>(char[])"
const VECTOR_UNITS := [
	[], [0x0000], [0x0000, 0x0001], [0x0041], [0x0041, 0x0000], [0x007f], [0x0080], [0x00ff],
	[0x0100], [0xffff], [0xd800], [0xdc00], [0xd800, 0xdc00], [0xd83d, 0xde00], [0xdc00, 0xd800],
	[0x0041, 0xd800], [0xd800, 0x0041], [0xfffd], [0x0065, 0x0301], [0x00e9], [0x0041, 0x0042], [0x0041], [0x0041, 0x0042, 0x0043]
]


static func _make(units: Array) -> Object:
	var result: Variant = StringRef.allocate_selected(CONSTRUCTOR, [units])
	assert(result is Completion and result.kind == Completion.Kind.NORMAL_VALUE)
	return result.payload


static func _eq(left: Object, right: Variant) -> bool:
	var result: Variant = left.java_invoke_equals__java_lang_Object([right])
	assert(result is Completion and result.kind == Completion.Kind.NORMAL_VALUE)
	return result.payload


static func evaluate() -> Dictionary:
	var matches := {}
	var vectors := []
	for units in VECTOR_UNITS:
		var value := _make(units)
		var copied: Array = value.java_invoke_toCharArray__().payload
		vectors.append({"units": units, "coder": value.adapter_coder(), "roundtrip": copied == units,
			"passed": copied == units})
	matches["all_23_vectors"] = vectors.size() == 23 and vectors.all(func(row): return row.passed)
	var empty := _make([])
	var latin := _make([0x00ff])
	var utf16 := _make([0x0100, 0xffff])
	var collision_a := _make([0x0100])
	var collision_b := _make([0x0000, 0x0001])
	matches["empty_latin1_coder"] = empty.adapter_coder() == 0
	matches["latin1_00ff_coder"] = latin.adapter_coder() == 0
	matches["utf16_coder"] = utf16.adapter_coder() == 1
	matches["coder_byte_collision_guard"] = not _eq(collision_a, collision_b)
	matches["nul_preserved"] = _make([0x0000, 0x0041]).java_invoke_toCharArray__().payload == [0x0000, 0x0041]
	matches["surrogate_units_preserved"] = _make([0xd800, 0xdc00]).java_invoke_toCharArray__().payload == [0xd800, 0xdc00]
	matches["surrogate_order_matters"] = not _eq(_make([0xd800, 0xdc00]), _make([0xdc00, 0xd800]))
	matches["no_normalization"] = not _eq(_make([0x00e9]), _make([0x0065, 0x0301]))
	matches["length_difference"] = not _eq(_make([0x0041]), _make([0x0041, 0x0000]))
	matches["same_content_distinct_allocations"] = _eq(_make([0x0041]), _make([0x0041]))
	matches["null_false"] = not _eq(latin, null)
	matches["non_string_false"] = not _eq(latin, ObjectRef.new())
	matches["cross_type_false"] = not _eq(latin, IntegerRef.allocate_selected("java.lang.Integer.<init>(int)", [255]).payload)
	matches["source_input_defensive_copy"] = false
	var source := [0x0041, 0x00ff]
	var retained := _make(source)
	source[0] = 0x0042
	matches["source_input_defensive_copy"] = retained.java_invoke_toCharArray__().payload == [0x0041, 0x00ff]
	var inspection: Array = retained.java_invoke_toCharArray__().payload
	inspection[0] = 0x0042
	matches["inspection_copy_defensive"] = retained.java_invoke_toCharArray__().payload == [0x0041, 0x00ff]
	var raw: PackedByteArray = retained.adapter_payload_bytes_copy()
	if raw.size() > 0:
		raw[0] = 0
	matches["payload_copy_defensive"] = retained.adapter_payload_bytes_copy() != raw
	matches["invalid_unit_refused"] = StringRef.allocate_selected(CONSTRUCTOR, [[0x10000]]).get_script() == Failure
	matches["repeat_construction_refused"] = retained.construct_selected(CONSTRUCTOR, [[0x41]]).get_script() == Failure
	return {"matches": matches, "vectors": vectors, "passed": matches.values().all(func(value): return value == true), "scope": "selected String(char[]) exact UTF-16/coder/toCharArray/equals only; zero source credit"}
