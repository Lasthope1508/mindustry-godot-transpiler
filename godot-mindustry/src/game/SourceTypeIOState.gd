extends RefCounted
class_name SourceTypeIOState

# TypeIO read-decode family (N2611, batch C8-27
# SLOT-A1 -- Tier A; N2622, batch C8-29
# SLOT-B1 -- Tier B; N2650, batch C8-34
# SLOT-A1 -- Tier A). N2650 adds the four
# content-ID lookups of TypeIO.java:1078-1125
# (readContent, readLiquid, readItem,
# readWeather), inserted in Java order between
# the N2611 functions. N2622 adds the six
# read-decode methods of TypeIO.java:417-839
# (readCommand, readStance, readBlock,
# validClientPlanConfig, readKick,
# readMarkerControl), inserted BEFORE the N2611
# block (Java 909-1222) in Java order. Frame: the
# GD functions receive the values the Java
# Reads stream would have produced, already
# read (precomputed) -- there is no stream in
# GD. Helper callees inside the Java bodies
# (readItem, readString, readStrings,
# content.getByID, Team.get, Effect.get,
# Sounds.getSound) are NOT ported; the frame
# supplies their resolved values. Function
# order follows the Java order (417 -> 1221).

# TypeIO.writeObject(Writes, Object) (N2876, TypeIO.java:42-155):
# instanceof dispatch writing a type-tag byte then the
# payload; tags 0-23 with 15 unused, Bullet/Seq write as
# null (tag 0), anything else throws
# IllegalArgumentException. Frame F1 op-list descriptor
# (main-thread approved write-frame 2026-12-12): the
# frame supplies an object descriptor dict whose "kind"
# names the Java runtime type plus its fields; GD
# returns the ordered narrowed write ops, no stream.
# Array guards throw ArcRuntimeException BEFORE any op
# (IntSeq/boolean[]/Vec2[]/int[]/Object[] over 1000,
# Point2[] over 255, byte[] over 40000); a null element
# or null TechNode content throws NullPointerException
# mid-stream with partial ops. Object[] recurses, so a
# nested throw keeps the ops already written. String
# and int[] delegate to the writeString/writeInts ops.
static func source_type_io_write_object_state(object: Dictionary) -> Dictionary:
	var kind: String = object.get("kind", "unknown")
	match kind:
		"null", "bullet", "seq":
			return {"ops": [["b", 0]], "throws": false, "error": ""}
		"integer":
			return {"ops": [["b", 1], ["i", wrapi(object.get("value", 0), -2147483648, 2147483648)]], "throws": false, "error": ""}
		"long":
			return {"ops": [["b", 2], ["l", object.get("value", 0)]], "throws": false, "error": ""}
		"float":
			return {"ops": [["b", 3], ["f", PackedFloat32Array([object.get("value", 0.0)])[0]]], "throws": false, "error": ""}
		"string":
			var ops: Array = [["b", 4]]
			ops.append_array(source_type_io_write_string_state(false, object.get("text", "")).get("ops"))
			return {"ops": ops, "throws": false, "error": ""}
		"content":
			return {"ops": [["b", 5], ["b", wrapi(object.get("content_type_ordinal", 0), -128, 128)], ["s", wrapi(object.get("id", 0), -32768, 32768)]], "throws": false, "error": ""}
		"int_seq":
			var items: Array = object.get("items", [])
			var size: int = object.get("size", items.size())
			if size > 1000:
				return {"ops": [], "throws": true, "error": "ArcRuntimeException: Array size too large: " + str(size)}
			var ops: Array = [["b", 6], ["s", wrapi(size, -32768, 32768)]]
			for i in range(size):
				if i >= items.size():
					return {"ops": ops, "throws": true, "error": "ArrayIndexOutOfBoundsException"}
				ops.append(["i", wrapi(items[i], -2147483648, 2147483648)])
			return {"ops": ops, "throws": false, "error": ""}
		"point2":
			return {"ops": [["b", 7], ["i", wrapi(object.get("x", 0), -2147483648, 2147483648)], ["i", wrapi(object.get("y", 0), -2147483648, 2147483648)]], "throws": false, "error": ""}
		"point2_array":
			var points: Array = object.get("points", [])
			if points.size() > 255:
				return {"ops": [], "throws": true, "error": "ArcRuntimeException: Array size too large: " + str(points.size())}
			var ops: Array = [["b", 8], ["b", wrapi(points.size(), -128, 128)]]
			for point in points:
				if point.get("is_null", false):
					return {"ops": ops, "throws": true, "error": "NullPointerException"}
				var packed: int = (wrapi(point.get("x", 0), -32768, 32768) << 16) | (wrapi(point.get("y", 0), -32768, 32768) & 0xFFFF)
				ops.append(["i", wrapi(packed, -2147483648, 2147483648)])
			return {"ops": ops, "throws": false, "error": ""}
		"tech_node":
			if object.get("content_is_null", false):
				return {"ops": [["b", 9]], "throws": true, "error": "NullPointerException"}
			return {"ops": [["b", 9], ["b", wrapi(object.get("content_type_ordinal", 0), -128, 128)], ["s", wrapi(object.get("content_id", 0), -32768, 32768)]], "throws": false, "error": ""}
		"boolean":
			return {"ops": [["b", 10], ["bool", object.get("value", false)]], "throws": false, "error": ""}
		"double":
			return {"ops": [["b", 11], ["d", object.get("value", 0.0)]], "throws": false, "error": ""}
		"building", "building_box":
			return {"ops": [["b", 12], ["i", wrapi(object.get("pos", 0), -2147483648, 2147483648)]], "throws": false, "error": ""}
		"laccess":
			return {"ops": [["b", 13], ["s", wrapi(object.get("ordinal", 0), -32768, 32768)]], "throws": false, "error": ""}
		"byte_array":
			var bytes: Array = object.get("bytes", [])
			if bytes.size() > 40000:
				return {"ops": [], "throws": true, "error": "ArcRuntimeException: Array size too large: " + str(bytes.size())}
			var values: Array = []
			for value in bytes:
				values.append(wrapi(value, -128, 128))
			return {"ops": [["b", 14], ["i", bytes.size()], ["bytes", values]], "throws": false, "error": ""}
		"boolean_array":
			var values: Array = object.get("values", [])
			if values.size() > 1000:
				return {"ops": [], "throws": true, "error": "ArcRuntimeException: Array size too large: " + str(values.size())}
			var ops: Array = [["b", 16], ["i", values.size()]]
			for value in values:
				ops.append(["bool", value])
			return {"ops": ops, "throws": false, "error": ""}
		"unit", "unit_box":
			return {"ops": [["b", 17], ["i", wrapi(object.get("id", 0), -2147483648, 2147483648)]], "throws": false, "error": ""}
		"vec2_array":
			var vecs: Array = object.get("vecs", [])
			if vecs.size() > 1000:
				return {"ops": [], "throws": true, "error": "ArcRuntimeException: Array size too large: " + str(vecs.size())}
			var ops: Array = [["b", 18], ["s", wrapi(vecs.size(), -32768, 32768)]]
			for vec in vecs:
				if vec.get("is_null", false):
					return {"ops": ops, "throws": true, "error": "NullPointerException"}
				ops.append(["f", PackedFloat32Array([vec.get("x", 0.0)])[0]])
				ops.append(["f", PackedFloat32Array([vec.get("y", 0.0)])[0]])
			return {"ops": ops, "throws": false, "error": ""}
		"vec2":
			return {"ops": [["b", 19], ["f", PackedFloat32Array([object.get("x", 0.0)])[0]], ["f", PackedFloat32Array([object.get("y", 0.0)])[0]]], "throws": false, "error": ""}
		"team":
			return {"ops": [["b", 20], ["b", wrapi(object.get("id", 0), -128, 128)]], "throws": false, "error": ""}
		"int_array":
			var ints: Array = object.get("ints", [])
			if ints.size() > 1000:
				return {"ops": [], "throws": true, "error": "ArcRuntimeException: Array size too large: " + str(ints.size())}
			var ops: Array = [["b", 21]]
			ops.append_array(source_type_io_write_ints_state(false, ints).get("ops"))
			return {"ops": ops, "throws": false, "error": ""}
		"object_array":
			var objects: Array = object.get("objects", [])
			if objects.size() > 1000:
				return {"ops": [], "throws": true, "error": "ArcRuntimeException: Array size too large: " + str(objects.size())}
			var ops: Array = [["b", 22], ["i", objects.size()]]
			for element in objects:
				var inner: Dictionary = source_type_io_write_object_state(element)
				ops.append_array(inner.get("ops"))
				if inner.get("throws", false):
					return {"ops": ops, "throws": true, "error": inner.get("error", "")}
			return {"ops": ops, "throws": false, "error": ""}
		"unit_command":
			return {"ops": [["b", 23], ["s", wrapi(object.get("id", 0), -32768, 32768)]], "throws": false, "error": ""}
		_:
			return {"ops": [], "throws": true, "error": "IllegalArgumentException: Unknown object type: " + str(object.get("class_name", ""))}

# TypeIO.readObject delegate family (N2863, C8-42 SLOT-A3, frame F1):
# five overload delegates to the 5-arg readObject; exact Java arguments
# pinned as ops, callee result descriptor. Java order, before writeMounts.

# TypeIO.readObject(Reads) -- stem type_io_read_object.
static func source_type_io_read_object_state(read_stream: Variant, result: Variant) -> Dictionary:
	return {"ops": [["read_object_boxed", read_stream, false]], "result": result, "completed": true}

# TypeIO.readObjectBoxed(Reads,boolean) -- stem type_io_read_object_boxed.
static func source_type_io_read_object_boxed_state(read_stream: Variant, box: bool, result: Variant) -> Dictionary:
	return {"ops": [["read_object", read_stream, box, null]], "result": result, "completed": true}

# TypeIO.readObject(Reads,boolean,ContentMapper) -- stem type_io_read_object_mapper.
static func source_type_io_read_object_mapper_state(read_stream: Variant, box: bool, mapper: Variant, result: Variant) -> Dictionary:
	return {"ops": [["read_object", read_stream, box, mapper, false]], "result": result, "completed": true}

# TypeIO.readObjectSafe(Reads) -- stem type_io_read_object_safe.
static func source_type_io_read_object_safe_state(read_stream: Variant, result: Variant) -> Dictionary:
	return {"ops": [["read_object", read_stream, false, null, true]], "result": result, "completed": true}

# TypeIO.readObject(Reads,boolean,ContentMapper,boolean) -- stem type_io_read_object_safe_flag.
static func source_type_io_read_object_safe_flag_state(read_stream: Variant, box: bool, mapper: Variant, safe: bool, result: Variant) -> Dictionary:
	return {"ops": [["read_object", read_stream, box, mapper, safe, true]], "result": result, "completed": true}

# TypeIO.readObject(Reads, boolean, ContentMapper,
# boolean, boolean) (N2877, TypeIO.java:178-269): the
# full 5-arg read behind the N2863 delegates; reads a
# signed type-tag byte then the payload, tags 0-23
# (15 is the legacy unit-command tag: one extra byte
# read and discarded, yields null), anything else
# throws IllegalArgumentException. Frame F1 byte-cursor
# descriptor: the frame supplies the ordered primitive
# reads the stream yields as [[kind, value], ...]
# (kind b/ub/s/us/i/l/f/d/bool/str/bytes) plus the
# box/mapper_present/safe/allow_arrays flags; GD
# consumes reads in Java order and returns the result
# descriptor plus reads_consumed, so throw points keep
# the partial consumption. maxArraySize is 1000 when
# safe else 200 (as coded, despite the comment);
# byte[] caps at 40000; Point2[] has NO size guard.
# Negative array lengths throw
# NegativeArraySizeException after the guard; nested
# arrays (allowArrays false, incl. Object[] recursion)
# throw before the length read. ContentType.all has
# 18 entries: an out-of-range type byte throws
# ArrayIndexOutOfBoundsException before the id read.
# Lookup results (content/tech node/building/unit)
# are frame-resolved via lookup_present. No Payload
# branch exists in this method body.
static func source_type_io_read_object_full_state(stream: Dictionary) -> Dictionary:
	var cursor: Dictionary = {"reads": stream.get("reads", []), "pos": 0}
	var outcome: Dictionary = _type_io_read_object_full_cursor(cursor, stream, stream.get("allow_arrays", true))
	return {"result": outcome.get("result"), "reads_consumed": cursor.get("pos"), "throws": outcome.get("throws", false), "error": outcome.get("error", "")}

static func _type_io_read_object_full_next(cursor: Dictionary) -> Dictionary:
	var reads: Array = cursor.get("reads")
	var pos: int = cursor.get("pos")
	if pos >= reads.size():
		return {"eof": true, "value": null}
	cursor["pos"] = pos + 1
	return {"eof": false, "value": reads[pos][1]}

static func _type_io_read_object_full_cursor(cursor: Dictionary, stream: Dictionary, allow_arrays: bool) -> Dictionary:
	var max_array_size: int = 1000 if stream.get("safe", false) else 200
	var tag_read: Dictionary = _type_io_read_object_full_next(cursor)
	if tag_read.get("eof"):
		return {"result": null, "throws": true, "error": "EOFException"}
	var tag: int = wrapi(tag_read.get("value"), -128, 128)
	match tag:
		0:
			return {"result": {"kind": "null"}, "throws": false, "error": ""}
		1:
			var v: Dictionary = _type_io_read_object_full_next(cursor)
			if v.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
			return {"result": {"kind": "integer", "value": wrapi(v.get("value"), -2147483648, 2147483648)}, "throws": false, "error": ""}
		2:
			var v: Dictionary = _type_io_read_object_full_next(cursor)
			if v.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
			return {"result": {"kind": "long", "value": v.get("value")}, "throws": false, "error": ""}
		3:
			var v: Dictionary = _type_io_read_object_full_next(cursor)
			if v.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
			return {"result": {"kind": "float", "value": PackedFloat32Array([v.get("value")])[0]}, "throws": false, "error": ""}
		4:
			var exists: Dictionary = _type_io_read_object_full_next(cursor)
			if exists.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
			if wrapi(exists.get("value"), -128, 128) == 0:
				return {"result": {"kind": "string", "text": null, "max_length": 1200 if stream.get("safe", false) else 0}, "throws": false, "error": ""}
			var text: Dictionary = _type_io_read_object_full_next(cursor)
			if text.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
			return {"result": {"kind": "string", "text": text.get("value"), "max_length": 1200 if stream.get("safe", false) else 0}, "throws": false, "error": ""}
		5, 9:
			var type_read: Dictionary = _type_io_read_object_full_next(cursor)
			if type_read.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
			var ordinal: int = wrapi(type_read.get("value"), -128, 128)
			if ordinal < 0 or ordinal >= 18:
				return {"result": null, "throws": true, "error": "ArrayIndexOutOfBoundsException: " + str(ordinal)}
			var id_read: Dictionary = _type_io_read_object_full_next(cursor)
			if id_read.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
			var content_id: int = wrapi(id_read.get("value"), -32768, 32768)
			if tag == 9:
				if not stream.get("lookup_present", true):
					return {"result": null, "throws": true, "error": "NullPointerException"}
				return {"result": {"kind": "tech_node", "content_type_ordinal": ordinal, "content_id": content_id}, "throws": false, "error": ""}
			return {"result": {"kind": "content", "content_type_ordinal": ordinal, "id": content_id, "via_mapper": stream.get("mapper_present", false), "present": stream.get("lookup_present", true)}, "throws": false, "error": ""}
		6:
			if not allow_arrays:
				return {"result": null, "throws": true, "error": "RuntimeException: Nested arrays are not allowed"}
			var len_read: Dictionary = _type_io_read_object_full_next(cursor)
			if len_read.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
			var length: int = wrapi(len_read.get("value"), -32768, 32768)
			if length > max_array_size:
				return {"result": null, "throws": true, "error": "RuntimeException: Invalid array size: " + str(length)}
			if length < 0:
				return {"result": null, "throws": true, "error": "NegativeArraySizeException: " + str(length)}
			var items: Array = []
			for i in range(length):
				var v: Dictionary = _type_io_read_object_full_next(cursor)
				if v.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
				items.append(wrapi(v.get("value"), -2147483648, 2147483648))
			return {"result": {"kind": "int_seq", "items": items}, "throws": false, "error": ""}
		7:
			var x: Dictionary = _type_io_read_object_full_next(cursor)
			if x.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
			var y: Dictionary = _type_io_read_object_full_next(cursor)
			if y.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
			return {"result": {"kind": "point2", "x": wrapi(x.get("value"), -2147483648, 2147483648), "y": wrapi(y.get("value"), -2147483648, 2147483648)}, "throws": false, "error": ""}
		8:
			if not allow_arrays:
				return {"result": null, "throws": true, "error": "RuntimeException: Nested arrays are not allowed"}
			var len_read: Dictionary = _type_io_read_object_full_next(cursor)
			if len_read.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
			var length: int = wrapi(len_read.get("value"), 0, 256)
			var points: Array = []
			for i in range(length):
				var v: Dictionary = _type_io_read_object_full_next(cursor)
				if v.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
				var packed: int = wrapi(v.get("value"), -2147483648, 2147483648)
				points.append({"x": wrapi(packed >> 16, -32768, 32768), "y": wrapi(packed & 0xFFFF, -32768, 32768)})
			return {"result": {"kind": "point2_array", "points": points}, "throws": false, "error": ""}
		10:
			var v: Dictionary = _type_io_read_object_full_next(cursor)
			if v.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
			return {"result": {"kind": "boolean", "value": v.get("value")}, "throws": false, "error": ""}
		11:
			var v: Dictionary = _type_io_read_object_full_next(cursor)
			if v.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
			return {"result": {"kind": "double", "value": v.get("value")}, "throws": false, "error": ""}
		12:
			var v: Dictionary = _type_io_read_object_full_next(cursor)
			if v.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
			if stream.get("box", false):
				return {"result": {"kind": "building_box", "pos": wrapi(v.get("value"), -2147483648, 2147483648)}, "throws": false, "error": ""}
			return {"result": {"kind": "building", "pos": wrapi(v.get("value"), -2147483648, 2147483648), "present": stream.get("lookup_present", true)}, "throws": false, "error": ""}
		13:
			var v: Dictionary = _type_io_read_object_full_next(cursor)
			if v.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
			var ordinal: int = wrapi(v.get("value"), -32768, 32768)
			if ordinal < 0 or ordinal >= stream.get("laccess_count", 0):
				return {"result": null, "throws": true, "error": "ArrayIndexOutOfBoundsException: " + str(ordinal)}
			return {"result": {"kind": "laccess", "ordinal": ordinal}, "throws": false, "error": ""}
		14:
			if not allow_arrays:
				return {"result": null, "throws": true, "error": "RuntimeException: Nested arrays are not allowed"}
			var len_read: Dictionary = _type_io_read_object_full_next(cursor)
			if len_read.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
			var length: int = wrapi(len_read.get("value"), -2147483648, 2147483648)
			if length > 40000:
				return {"result": null, "throws": true, "error": "RuntimeException: Invalid array size: " + str(length)}
			if length < 0:
				return {"result": null, "throws": true, "error": "NegativeArraySizeException: " + str(length)}
			var bytes_read: Dictionary = _type_io_read_object_full_next(cursor)
			if bytes_read.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
			var values: Array = []
			for value in bytes_read.get("value"):
				values.append(wrapi(value, -128, 128))
			return {"result": {"kind": "byte_array", "bytes": values}, "throws": false, "error": ""}
		15:
			var discarded: Dictionary = _type_io_read_object_full_next(cursor)
			if discarded.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
			return {"result": {"kind": "null"}, "throws": false, "error": ""}
		16:
			if not allow_arrays:
				return {"result": null, "throws": true, "error": "RuntimeException: Nested arrays are not allowed"}
			var len_read: Dictionary = _type_io_read_object_full_next(cursor)
			if len_read.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
			var length: int = wrapi(len_read.get("value"), -2147483648, 2147483648)
			if length > max_array_size:
				return {"result": null, "throws": true, "error": "RuntimeException: Invalid array size: " + str(length)}
			if length < 0:
				return {"result": null, "throws": true, "error": "NegativeArraySizeException: " + str(length)}
			var values: Array = []
			for i in range(length):
				var v: Dictionary = _type_io_read_object_full_next(cursor)
				if v.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
				values.append(v.get("value"))
			return {"result": {"kind": "boolean_array", "values": values}, "throws": false, "error": ""}
		17:
			var v: Dictionary = _type_io_read_object_full_next(cursor)
			if v.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
			if stream.get("box", false):
				return {"result": {"kind": "unit_box", "id": wrapi(v.get("value"), -2147483648, 2147483648)}, "throws": false, "error": ""}
			return {"result": {"kind": "unit", "id": wrapi(v.get("value"), -2147483648, 2147483648), "present": stream.get("lookup_present", true)}, "throws": false, "error": ""}
		18:
			if not allow_arrays:
				return {"result": null, "throws": true, "error": "RuntimeException: Nested arrays are not allowed"}
			var len_read: Dictionary = _type_io_read_object_full_next(cursor)
			if len_read.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
			var length: int = wrapi(len_read.get("value"), -32768, 32768)
			if length > max_array_size:
				return {"result": null, "throws": true, "error": "RuntimeException: Invalid array size: " + str(length)}
			if length < 0:
				return {"result": null, "throws": true, "error": "NegativeArraySizeException: " + str(length)}
			var vecs: Array = []
			for i in range(length):
				var x: Dictionary = _type_io_read_object_full_next(cursor)
				if x.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
				var y: Dictionary = _type_io_read_object_full_next(cursor)
				if y.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
				vecs.append({"x": PackedFloat32Array([x.get("value")])[0], "y": PackedFloat32Array([y.get("value")])[0]})
			return {"result": {"kind": "vec2_array", "vecs": vecs}, "throws": false, "error": ""}
		19:
			var x: Dictionary = _type_io_read_object_full_next(cursor)
			if x.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
			var y: Dictionary = _type_io_read_object_full_next(cursor)
			if y.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
			return {"result": {"kind": "vec2", "x": PackedFloat32Array([x.get("value")])[0], "y": PackedFloat32Array([y.get("value")])[0]}, "throws": false, "error": ""}
		20:
			var v: Dictionary = _type_io_read_object_full_next(cursor)
			if v.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
			return {"result": {"kind": "team", "id": wrapi(v.get("value"), 0, 256)}, "throws": false, "error": ""}
		21:
			var len_read: Dictionary = _type_io_read_object_full_next(cursor)
			if len_read.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
			var length: int = wrapi(len_read.get("value"), -32768, 32768)
			if length < 0:
				return {"result": null, "throws": true, "error": "NegativeArraySizeException: " + str(length)}
			var ints: Array = []
			for i in range(length):
				var v: Dictionary = _type_io_read_object_full_next(cursor)
				if v.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
				ints.append(wrapi(v.get("value"), -2147483648, 2147483648))
			return {"result": {"kind": "int_array", "ints": ints}, "throws": false, "error": ""}
		22:
			if not allow_arrays:
				return {"result": null, "throws": true, "error": "RuntimeException: Nested arrays are not allowed"}
			var len_read: Dictionary = _type_io_read_object_full_next(cursor)
			if len_read.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
			var length: int = wrapi(len_read.get("value"), -2147483648, 2147483648)
			if length > max_array_size:
				return {"result": null, "throws": true, "error": "RuntimeException: Invalid array size: " + str(length)}
			if length < 0:
				return {"result": null, "throws": true, "error": "NegativeArraySizeException: " + str(length)}
			var objects: Array = []
			for i in range(length):
				var inner: Dictionary = _type_io_read_object_full_cursor(cursor, stream, false)
				if inner.get("throws", false):
					return {"result": null, "throws": true, "error": inner.get("error", "")}
				objects.append(inner.get("result"))
			return {"result": {"kind": "object_array", "objects": objects}, "throws": false, "error": ""}
		23:
			var v: Dictionary = _type_io_read_object_full_next(cursor)
			if v.get("eof"): return {"result": null, "throws": true, "error": "EOFException"}
			return {"result": {"kind": "unit_command", "id": wrapi(v.get("value"), 0, 65536)}, "throws": false, "error": ""}
		_:
			return {"result": null, "throws": true, "error": "IllegalArgumentException: Unknown object type: " + str(tag)}

# TypeIO.writePayload (N2916, TypeIO.java:271-273):
# delegate descriptor; the callee argument order is
# reversed against the wrapper signature, payload
# first, and neither argument is validated, so null
# tokens reach the callee unchanged.
static func source_type_io_write_payload_state(writes: Variant, payload: Variant, payload_write_throws: bool) -> Dictionary:
	var ops: Array = [["payload_write", payload, writes]]
	if payload_write_throws:
		return {"ops": ops, "forwarded_payload": payload, "forwarded_writes": writes, "arg_order": ["payload", "writes"], "thrown_error": "callee_throw", "thrown_stage": "payload_write"}
	return {"ops": ops, "forwarded_payload": payload, "forwarded_writes": writes, "arg_order": ["payload", "writes"], "thrown_error": null, "thrown_stage": null}

# TypeIO.readPayload (N2916, TypeIO.java:275-277):
# delegate descriptor; the callee result returns
# verbatim, null included, and the stream argument
# is forwarded without validation.
static func source_type_io_read_payload_state(read_stream: Variant, payload_read_result: Variant, payload_read_throws: bool) -> Dictionary:
	var ops: Array = [["payload_read", read_stream]]
	if payload_read_throws:
		return {"ops": ops, "result": null, "thrown_error": "callee_throw", "thrown_stage": "payload_read"}
	return {"ops": ops, "result": payload_read_result, "thrown_error": null, "thrown_stage": null}

# TypeIO.writeMounts (N2731, TypeIO.java:279-287):
# public static void writeMounts(Writes writes, WeaponMount[] mounts){
# writes.b(mounts.length);
# for(WeaponMount m : mounts){
# writes.b((m.shoot ? 1 : 0) | (m.rotate ? 2 : 0));
# writes.f(m.aimX);
# writes.f(m.aimY); } }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [[kind, narrowed_value], ...] -- there is no
# stream in GD. Java narrowing is replicated in
# GD with wrapi / float32 narrowing.
# no null check in Java: a null array throws
# NullPointerException on mounts.length before
# any op, modeled as ops=[] plus throws=true.
# The length byte narrows to signed byte
# (truncates past 127) while every mount still
# writes its state byte (shoot bit 1, rotate
# bit 2) and aim floats narrowed to float32.
# A null mount element throws mid-stream after
# the length and earlier mounts: partial ops
# plus throws=true.
static func source_type_io_write_mounts_state(is_null: bool, mounts: Array) -> Dictionary:
	if is_null:
		return {"ops": [], "throws": true}
	var ops: Array = [["b", wrapi(mounts.size(), -128, 128)]]
	for mount in mounts:
		if mount.get("is_null", false):
			return {"ops": ops, "throws": true}
		ops.append(["b", (1 if mount.get("shoot", false) else 0) | (2 if mount.get("rotate", false) else 0)])
		ops.append(["f", PackedFloat32Array([mount.get("aim_x", 0.0)])[0]])
		ops.append(["f", PackedFloat32Array([mount.get("aim_y", 0.0)])[0]])
	return {"ops": ops, "throws": false}

# TypeIO.readMounts(Reads, WeaponMount[]) (TypeIO.java:288-304):
#     public static WeaponMount[] readMounts(Reads read, WeaponMount[] mounts){
#         byte len = read.b();
#         for(int i = 0; i < len; i++){
#             byte state = read.b();
#             float ax = read.f(), ay = read.f();
#
#             if(i <= mounts.length - 1){
#                 WeaponMount m = mounts[i];
#                 m.aimX = ax;
#                 m.aimY = ay;
#                 m.shoot = (state & 1) != 0;
#                 m.rotate = (state & 2) != 0;
#             }
#         }
#
#         return mounts;
#     }
# Frame: the frame supplies the already-read byte
# length, the precomputed mount array and the
# already-read per-entry (state, aimX, aimY) values
# as "entries" dicts -- there is no stream in GD.
# Only entries whose index fits the array update a
# mount (the Java `i <= mounts.length - 1` guard);
# extra entries are consumed by the frame and
# ignored. Each mount entry is an {"aim_x",
# "aim_y", "shoot", "rotate"} dict. First function
# in the file, in Java order (288 before 309
# readMounts).
static func source_type_io_read_mounts_array_state(length: int, mounts: Array, entries: Array) -> Dictionary:
	var result: Array = mounts.duplicate(true)
	for i in range(mini(length, result.size())):
		var entry: Dictionary = entries[i]
		result[i]["aim_x"] = entry.get("aim_x")
		result[i]["aim_y"] = entry.get("aim_y")
		result[i]["shoot"] = (int(entry.get("state")) & 1) != 0
		result[i]["rotate"] = (int(entry.get("state")) & 2) != 0
	return {"mounts": result}

# TypeIO.readMounts(Reads) (TypeIO.java:309-313):
#     public static WeaponMount[] readMounts(Reads read){
#         read.skip(read.b() * (1 + 4 + 4));
#
#         return noMounts;
#     }
# Frame: the frame supplies the already-read byte
# length; the Java skip consumes length * 9 bytes
# (1 state byte + 4 + 4 aim floats per mount) and
# the result is always the empty noMounts array --
# the skipped bytes are never decoded.
static func source_type_io_read_mounts_state(length: int) -> Dictionary:
	return {"mounts": []}

# TypeIO.readAbilities(Reads, Ability[]) (TypeIO.java:315-330):
#     public static Ability[] readAbilities(Reads read, Ability[] abilities){
#         byte len = read.b();
#
#         if(len != abilities.length){
#             abilities = new Ability[len];
#             for(int i = 0; i < len; i++) abilities[i] = new EmptyDataAbility();
#         }
#
#         for(int i = 0; i < len; i++){
#             float data = read.f();
#             if(abilities.length > i){
#                 abilities[i].data = data;
#             }
#         }
#         return abilities;
#     }
# Frame: the frame supplies the already-read byte
# length, the precomputed ability array (each entry
# a {"kind", "data"} dict) and the already-read
# data floats -- there is no stream in GD. When the
# length differs from the array size the result is
# a fresh array of EmptyDataAbility entries;
# otherwise the existing entries keep their kind
# and only their data is overwritten. The
# `abilities.length > i` guard is dead in Java
# (after the realloc the length always equals len)
# and is not needed in GD.
static func source_type_io_read_abilities_array_state(length: int, abilities: Array, data_values: Array) -> Dictionary:
	var result: Array = []
	if length != abilities.size():
		for i in range(length):
			result.append({"kind": "EmptyDataAbility", "data": data_values[i]})
	else:
		result = abilities.duplicate(true)
		for i in range(length):
			result[i]["data"] = data_values[i]
	return {"abilities": result}

# TypeIO.writeAbilities (N2731, TypeIO.java:332-337):
# public static void writeAbilities(Writes write, Ability[] abilities){
# write.b(abilities.length);
# for(var a : abilities){
# write.f(a.data); } }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [[kind, narrowed_value], ...] -- there is no
# stream in GD. Java narrowing is replicated in
# GD with wrapi / float32 narrowing.
# no null check in Java: a null array throws
# NullPointerException on abilities.length
# before any op, modeled as ops=[] plus
# throws=true. The length byte narrows to
# signed byte (truncates past 127) while every
# ability still writes its data float narrowed
# to float32. A null ability element throws
# mid-stream: partial ops plus throws=true.
static func source_type_io_write_abilities_state(is_null: bool, abilities: Array) -> Dictionary:
	if is_null:
		return {"ops": [], "throws": true}
	var ops: Array = [["b", wrapi(abilities.size(), -128, 128)]]
	for ability in abilities:
		if ability.get("is_null", false):
			return {"ops": ops, "throws": true}
		ops.append(["f", PackedFloat32Array([ability.get("data", 0.0)])[0]])
	return {"ops": ops, "throws": false}

# TypeIO.readAbilities(Reads) (TypeIO.java:341-344):
#     public static Ability[] readAbilities(Reads read){
#         read.skip(read.b());
#         return noAbilities;
#     }
# Frame: the frame supplies the already-read byte
# length (the number of bytes the Java skip
# consumes) and the result is always the empty
# noAbilities array -- the skipped bytes are never
# decoded. The single-arg overload; the array
# overload above is readAbilities_array.
static func source_type_io_read_abilities_state(length: int) -> Dictionary:
	return {"abilities": []}

# TypeIO.writeUnitContainer (N2818, TypeIO.java:346-351):
# public static void writeUnitContainer(Writes write, UnitSyncContainer cont){
# write.i(cont.unit.id);
# write.b(cont.unit.classId() & 0xFF);
# cont.unit.beforeWrite();
# cont.unit.writeSync(write); }
# Frame: stream/entity-descriptor (main thread
# confirmed 2026-12-16, C8-39 B1/B2 precedent):
# ops list, no live stream in GD. Inputs are the
# precomputed unit id and classId() callee result.
# The class id is masked & 0xFF in Java, then
# write.b narrows to signed byte (200 -> -56).
# beforeWrite runs AFTER both writes, writeSync
# last; their bodies are callee tokens, not
# ported here. No null check in Java: a null
# container or null unit throws before any op.
static func source_type_io_write_unit_container_state(cont_is_null: bool, unit_is_null: bool, unit_id: int, class_id: int) -> Dictionary:
	if cont_is_null or unit_is_null:
		return {"ops": [], "throws": true}
	var ops: Array = [["i", wrapi(unit_id, -2147483648, 2147483648)], ["b", wrapi(class_id & 0xFF, -128, 128)], ["before_write"], ["write_sync"]]
	return {"ops": ops, "throws": false}

# TypeIO.readUnitContainer (N2818, TypeIO.java:353-384):
# read int id, unsigned byte typeID; look the unit
# up in Groups.unit by id. Missing: create via
# EntityMapping.map(typeID & 0xFF).get(), set its
# id, and mark add only when netClient does not
# already use that id. readSync always runs;
# created entities then snapSync; added entities
# then add() + addRemovedEntity(id). The return
# is always null ("no need to actually return
# anything"). Frame: stream/entity-descriptor --
# id/type_id are the already-read values, entity
# tokens are the callee results (Groups lookup,
# EntityMapping create, isEntityUsed); callee
# bodies are NOT ported. A null mapped entity
# throws at entity.id(id) after the two reads.
static func source_type_io_read_unit_container_state(id: int, type_id: int, existing_entity: Variant, mapped_entity: Variant, is_entity_used: bool) -> Dictionary:
	var ops: Array = [["read_i", id], ["read_ub", type_id]]
	if existing_entity != null:
		ops.append(["read_sync", existing_entity])
		return {"ops": ops, "result": null, "entity": existing_entity, "created": false, "added": false, "is_entity_used_checked": false, "throws": false}
	ops.append(["map_get", type_id & 0xFF])
	if mapped_entity == null:
		return {"ops": ops, "result": null, "entity": null, "created": false, "added": false, "is_entity_used_checked": false, "throws": true}
	ops.append(["set_id", id])
	var added: bool = not is_entity_used
	ops.append(["read_sync", mapped_entity])
	ops.append(["snap_sync", mapped_entity])
	if added:
		ops.append(["add", mapped_entity])
		ops.append(["add_removed_entity", id])
	return {"ops": ops, "result": null, "entity": mapped_entity, "created": true, "added": added, "is_entity_used_checked": true, "throws": false}

# TypeIO.writeUnit (N2713, TypeIO.java:386-396):
# public static void writeUnit(Writes write, Unit unit){
# write.b(unit == null ? 0 : unit instanceof BlockUnitc ? 1 : 2);
# if(unit instanceof BlockUnitc){ write.i(((BlockUnitc)unit).tile().pos()); }
# else if(unit == null){ write.i(0); }
# else{ write.i(unit.id); } }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [[kind, narrowed_value], ...] -- there is no
# stream in GD. Java narrowing is replicated in
# GD with wrapi / float32 narrowing.
# null is tolerated: tag byte 0 then int 0. A
# BlockUnitc writes tag 1 then tile pos as int;
# any other unit writes tag 2 then unit id as
# int, narrowed to signed 32-bit. The
# instanceof test is false for null and the tag
# ternary tests null first, so is_block_unit is
# ignored when is_null.
static func source_type_io_write_unit_state(is_null: bool, is_block_unit: bool, tile_pos: int, unit_id: int) -> Dictionary:
	if is_null:
		return {"ops": [["b", 0], ["i", 0]]}
	if is_block_unit:
		return {"ops": [["b", 1], ["i", wrapi(tile_pos, -2147483648, 2147483648)]]}
	return {"ops": [["b", 2], ["i", wrapi(unit_id, -2147483648, 2147483648)]]}

# TypeIO.readUnit (N2818, TypeIO.java:399-411):
# read byte type, then int id -- the id is read
# BEFORE any type check, so it is consumed even
# for type 0. Type 0 returns null with no lookup;
# type 2 returns Groups.unit.getByID(id) (null
# when missing); type 1 returns the ControlBlock
# building's unit, null when the building is
# missing or not a ControlBlock; any other type
# byte falls through to null with no lookup.
# Frame: stream/entity-descriptor -- type_byte/id
# are the already-read values, unit/building/
# tile_unit tokens are the callee results.
static func source_type_io_read_unit_state(type_byte: int, id: int, unit: Variant, building: Variant, is_control_block: bool, tile_unit: Variant) -> Dictionary:
	var ops: Array = [["read_b", type_byte], ["read_i", id]]
	if type_byte == 0:
		return {"ops": ops, "result": null, "unit_lookup_checked": false, "building_checked": false}
	if type_byte == 2:
		ops.append(["unit_get_by_id", id])
		return {"ops": ops, "result": unit, "unit_lookup_checked": true, "building_checked": false}
	if type_byte == 1:
		ops.append(["world_build", id])
		var result: Variant = tile_unit if building != null and is_control_block else null
		return {"ops": ops, "result": result, "unit_lookup_checked": false, "building_checked": true}
	return {"ops": ops, "result": null, "unit_lookup_checked": false, "building_checked": false}

# TypeIO.writeCommand (N2711, TypeIO.java:413-415):
# public static void writeCommand(Writes write, @Nullable UnitCommand command){
# write.b(command == null ? 255 : command.id);
# }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [["b"|"s"|"i", narrowed_value], ...] -- there
# is no stream in GD. Inputs are the precomputed
# id/ordinal/pos/rgba scalars plus is_null;
# Java narrowing ((byte) cast, write.b/s/i) is
# replicated in GD with wrapi. null writes 255 (narrowed to byte -1); a non-null id of 255 collides with null on the wire, faithfully.
static func source_type_io_write_command_state(is_null: bool, command_id: int) -> Dictionary:
	return {"ops": [["b", wrapi(255 if is_null else command_id, -128, 128)]]}

# TypeIO.readCommand(Reads) (TypeIO.java:417-420):
#     public static @Nullable UnitCommand readCommand(Reads read){
#         int val = read.ub();
#         return val == 255 ? null : content.unitCommand(val);
#     }
# Frame: the frame supplies the already-read
# unsigned byte as `value` and the content name
# the frame resolved from content.unitCommand(val)
# (the callee is NOT ported by this slice); 255
# means "no command" and the result is null.
static func source_type_io_read_command_state(value: int, command_name: Variant) -> Dictionary:
	return {"command": null if value == 255 else command_name}

# TypeIO.writeStance (N2711, TypeIO.java:422-424):
# public static void writeStance(Writes write, @Nullable UnitStance stance){
# write.b(stance == null ? 255 : stance.id);
# }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [["b"|"s"|"i", narrowed_value], ...] -- there
# is no stream in GD. Inputs are the precomputed
# id/ordinal/pos/rgba scalars plus is_null;
# Java narrowing ((byte) cast, write.b/s/i) is
# replicated in GD with wrapi. null writes 255 (narrowed to byte -1); a non-null id of 255 collides with null on the wire, faithfully.
static func source_type_io_write_stance_state(is_null: bool, stance_id: int) -> Dictionary:
	return {"ops": [["b", wrapi(255 if is_null else stance_id, -128, 128)]]}

# TypeIO.readStance(Reads) (TypeIO.java:426-430):
#     public static UnitStance readStance(Reads read){
#         int val = read.ub();
#         return val == 255 || val >= content.unitStances().size ? UnitStance.stop : content.unitStance(val);
#     }
# Frame: the frame supplies the already-read
# unsigned byte as `value` and the stance names
# in id order as `stance_names` (stop/holdfire/
# patrol/holdposition...); the callee
# content.unitStance(val) is NOT ported by this
# slice. Out-of-range values fall back to
# UnitStance.stop, whose name is "stop".
static func source_type_io_read_stance_state(value: int, stance_names: Array) -> Dictionary:
	return {"stance": "stop" if value == 255 or value >= stance_names.size() else stance_names[value]}

# TypeIO.writePosEntity (N2711, TypeIO.java:432-434):
# public static void writePosEntity(Writes write, Posc entity){
# write.i(entity == null ? -1 : entity.id());
# }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [["b"|"s"|"i", narrowed_value], ...] -- there
# is no stream in GD. Inputs are the precomputed
# id/ordinal/pos/rgba scalars plus is_null;
# Java narrowing ((byte) cast, write.b/s/i) is
# replicated in GD with wrapi. null writes -1; a non-null id of -1 collides with null on the wire, faithfully.
static func source_type_io_write_pos_entity_state(is_null: bool, entity_id: int) -> Dictionary:
	return {"ops": [["i", wrapi(-1 if is_null else entity_id, -2147483648, 2147483648)]]}

# TypeIO.readPosEntity (N2818, TypeIO.java:436-438):
# public static Posc readPosEntity(Reads read){
# return (Posc)Groups.sync.getByID(read.i()); }
# Frame: stream/entity-descriptor -- id is the
# already-read int, entity is the Groups.sync
# lookup callee result (null when missing; the
# -1 written for a null entity is looked up like
# any other id).
static func source_type_io_read_pos_entity_state(id: int, entity: Variant) -> Dictionary:
	return {"ops": [["read_i", id], ["sync_get_by_id", id]], "result": entity}

# TypeIO.writeEntity (N2711, TypeIO.java:440-442):
# public static void writeEntity(Writes write, Entityc entity){
# write.i(entity == null ? -1 : entity.id());
# }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [["b"|"s"|"i", narrowed_value], ...] -- there
# is no stream in GD. Inputs are the precomputed
# id/ordinal/pos/rgba scalars plus is_null;
# Java narrowing ((byte) cast, write.b/s/i) is
# replicated in GD with wrapi. null writes -1; a non-null id of -1 collides with null on the wire, faithfully.
static func source_type_io_write_entity_state(is_null: bool, entity_id: int) -> Dictionary:
	return {"ops": [["i", wrapi(-1 if is_null else entity_id, -2147483648, 2147483648)]]}

# TypeIO.readEntity (N2818, TypeIO.java:444-446):
# public static <T extends Entityc> T readEntity(Reads read){
# return (T)Groups.sync.getByID(read.i()); }
# Frame: stream/entity-descriptor -- same shape
# as readPosEntity; the generic cast is unchecked
# erasure in Java, so the lookup token passes
# through unchanged whatever its kind.
static func source_type_io_read_entity_state(id: int, entity: Variant) -> Dictionary:
	return {"ops": [["read_i", id], ["sync_get_by_id", id]], "result": entity}

# TypeIO.writeBuilding (N2711, TypeIO.java:448-450):
# public static void writeBuilding(Writes write, Building tile){
# write.i(tile == null ? -1 : tile.pos());
# }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [["b"|"s"|"i", narrowed_value], ...] -- there
# is no stream in GD. Inputs are the precomputed
# id/ordinal/pos/rgba scalars plus is_null;
# Java narrowing ((byte) cast, write.b/s/i) is
# replicated in GD with wrapi. null writes -1 (not Point2.pack, unlike writeTile); pos is the precomputed tile.pos().
static func source_type_io_write_building_state(is_null: bool, pos: int) -> Dictionary:
	return {"ops": [["i", wrapi(-1 if is_null else pos, -2147483648, 2147483648)]]}

# TypeIO.readBuilding (N2818, TypeIO.java:452-454):
# public static Building readBuilding(Reads read){
# return world.build(read.i()); }
# Frame: stream/entity-descriptor -- pos is the
# already-read packed int, building is the
# world.build callee result (null when no
# building sits there; the -1 written for a null
# tile is looked up like any other pos).
static func source_type_io_read_building_state(pos: int, building: Variant) -> Dictionary:
	return {"ops": [["read_i", pos], ["world_build", pos]], "result": building}

# TypeIO.writeTile (N2711, TypeIO.java:456-458):
# public static void writeTile(Writes write, Tile tile){
# write.i(tile == null ? Point2.pack(-1, -1) : tile.pos());
# }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [["b"|"s"|"i", narrowed_value], ...] -- there
# is no stream in GD. Inputs are the precomputed
# id/ordinal/pos/rgba scalars plus is_null;
# Java narrowing ((byte) cast, write.b/s/i) is
# replicated in GD with wrapi. null writes Point2.pack(-1, -1), replicated in GD from the arc formula ((short)x << 16) | ((short)y & 0xFFFF), which evaluates to -1.
static func source_type_io_write_tile_state(is_null: bool, pos: int) -> Dictionary:
	var null_pos: int = ((-1 & 0xFFFF) << 16) | ((-1) & 0xFFFF)
	return {"ops": [["i", wrapi(null_pos if is_null else pos, -2147483648, 2147483648)]]}

# TypeIO.readTile (N2819, TypeIO.java:460-462):
# public static Tile readTile(Reads read){
# return world.tile(read.i());
# }
# Frame: stream-descriptor -- read int packed pos,
# return world.tile token; -1 (writeTile null
# sentinel) looked up like any pos.
static func source_type_io_read_tile_state(pos: int, tile: Variant) -> Dictionary:
	return {"ops": [["read_i", pos], ["world_tile", pos]], "result": tile}

# TypeIO.writeBlock (N2711, TypeIO.java:464-466):
# public static void writeBlock(Writes write, Block block){
# write.s(block == null ? -1 : block.id);
# }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [["b"|"s"|"i", narrowed_value], ...] -- there
# is no stream in GD. Inputs are the precomputed
# id/ordinal/pos/rgba scalars plus is_null;
# Java narrowing ((byte) cast, write.b/s/i) is
# replicated in GD with wrapi. null writes short -1; block ids narrow to signed short.
static func source_type_io_write_block_state(is_null: bool, block_id: int) -> Dictionary:
	return {"ops": [["s", wrapi(-1 if is_null else block_id, -32768, 32768)]]}

# TypeIO.readBlock(Reads) (TypeIO.java:468-471):
#     public static Block readBlock(Reads read){
#         short id = read.s();
#         return id == -1 ? null : content.block(id);
#     }
# Frame: the frame supplies the already-read
# short as `id` and the content name the frame
# resolved from content.block(id) (the callee
# is NOT ported by this slice); -1 means "no
# block" and the result is null.
static func source_type_io_read_block_state(id: int, block_name: Variant) -> Dictionary:
	return {"block": null if id == -1 else block_name}

# TypeIO.getMaxPlans(Queue) (N2655, TypeIO.java:474-497):
#     public static int getMaxPlans(Queue<BuildPlan> plans){
#         //limit to prevent buffer overflows
#         int used = Math.min(plans.size, maxSyncedPlans);
#         int totalLength = 0;
#
#         //prevent buffer overflow by checking config length
#         for(int i = 0; i < used; i++){
#             BuildPlan plan = plans.get(i);
#             if(plan.config instanceof byte[] b){
#                 totalLength += b.length;
#             }
#
#             if(plan.config instanceof String b){
#                 totalLength += b.length();
#             }
#
#             if(totalLength > 500){
#                 used = i + 1;
#                 break;
#             }
#         }
#
#         return used;
#     }
# Frame: the plan count, the maxSyncedPlans cap
# (TypeIO.java:40, 20) and the per-plan config
# descriptors are precomputed -- there is no live
# BuildPlan queue in GD. Each config entry is a
# {"kind", "length"} dict; kind "bytes" or "string"
# adds its length, any other kind adds nothing
# (a config that is neither byte[] nor String).
# GD replicates the loop exactly, including the
# early stop (used = i + 1) once the total passes
# 500. Second of the four N2655 bundled methods
# (TypeIO.java:474), between readBlock (TypeIO.java:468)
# and readClientPlans (TypeIO.java:621) in Java order.
static func source_type_io_get_max_plans_state(plan_count: int, max_synced_plans: int, configs: Array) -> Dictionary:
	var used: int = mini(plan_count, max_synced_plans)
	var total_length: int = 0
	for i in range(used):
		var config: Dictionary = configs[i]
		if config.get("kind") == "bytes" or config.get("kind") == "string":
			total_length += int(config.get("length", 0))
		if total_length > 500:
			used = i + 1
			break
	return {"used": used}

# TypeIO.writePlansQueueNet (N2795, TypeIO.java:500-512):
# null queue writes int -1 and returns; otherwise
# the getMaxPlans callee result (used) is written
# as int, then writePlan per index below used in
# visited order. Stream-descriptor frame (main
# thread confirmed 2026-12-15, C8-38 B1-B4
# precedent): ops list, no live stream in GD.
# used past the descriptor list throws keeping
# partial ops.
static func source_type_io_write_plans_queue_net_state(is_null: bool, used: int, plans: Array) -> Dictionary:
	if is_null:
		return {"ops": [["i", -1]], "count": 0, "throws": false}
	var ops: Array = [["i", used]]
	var count: int = 0
	for i in range(used):
		if i >= plans.size():
			return {"ops": ops, "count": count, "throws": true}
		ops.append(["write_plan", plans[i]])
		count += 1
	return {"ops": ops, "count": count, "throws": false}

# TypeIO.readPlansQueueNet (N2795, TypeIO.java:514-523):
# read int used; -1 returns a null queue; used over
# maxSyncedPlans (20, TypeIO.java:40) throws the
# exact Queue too long message before any readPlan;
# otherwise readPlan per index into a fresh queue.
# used below -1 skips the loop: empty queue.
static func source_type_io_read_plans_queue_net_state(used: int, plans: Array) -> Dictionary:
	var ops: Array = [["read_i", used]]
	if used == -1:
		return {"ops": ops, "result": [], "is_null": true, "error": "", "throws": false}
	if used > 20:
		return {"ops": ops, "result": [], "is_null": false, "error": "Queue too long: " + str(used), "throws": true}
	var result: Array = []
	for i in range(used):
		ops.append(["read_plan", plans[i]])
		result.append(plans[i])
	return {"ops": ops, "result": result, "is_null": false, "error": "", "throws": false}

# TypeIO.readPlansQueue (N2795, TypeIO.java:525-534):
# save-side shape WITHOUT the maxSyncedPlans cap;
# -1 returns a null queue, otherwise readPlan per
# index in visited order; used below -1 returns an
# empty queue.
static func source_type_io_read_plans_queue_state(used: int, plans: Array) -> Dictionary:
	var ops: Array = [["read_i", used]]
	if used == -1:
		return {"ops": ops, "result": [], "is_null": true}
	var result: Array = []
	for i in range(used):
		ops.append(["read_plan", plans[i]])
		result.append(plans[i])
	return {"ops": ops, "result": result, "is_null": false}

# TypeIO.writePlan (N2795, TypeIO.java:536-545):
# byte breaking 1/0, int Point2.pack(x, y) with arc
# short narrowing; breaking stops there. Place
# writes short block id, byte rotation (narrowed),
# byte 1 (always has config), then the writeObject
# config callee-result ops -- the F1 writeObject
# body is NOT ported here. Null plan throws before
# any op; null block throws after the pack op.
static func source_type_io_write_plan_state(plan: Dictionary) -> Dictionary:
	if plan.get("is_null", false):
		return {"ops": [], "throws": true}
	var breaking: bool = plan.get("breaking", false)
	var packed: int = (wrapi(plan.get("x", 0), -32768, 32768) << 16) | (wrapi(plan.get("y", 0), -32768, 32768) & 0xFFFF)
	var ops: Array = [["b", 1 if breaking else 0], ["i", wrapi(packed, -2147483648, 2147483648)]]
	if not breaking:
		if plan.get("block_is_null", false):
			return {"ops": ops, "throws": true}
		ops.append(["s", wrapi(plan.get("block_id", 0), -32768, 32768)])
		ops.append(["b", wrapi(plan.get("rotation", 0), -128, 128)])
		ops.append(["b", 1])
		ops.append_array(plan.get("config_ops", []))
	return {"ops": ops, "throws": false}

# TypeIO.readPlan (N2795, TypeIO.java:547-572):
# byte type and int packed position first; a null
# world tile returns a null plan with no further
# reads. Type exactly 1 is a breaking plan at the
# unpacked point. Any other type reads short
# block, byte rotation, byte hasConfig (== 1
# exactly) and ALWAYS the readObjectSafe config
# callee result (legacy; F1 body not ported),
# assigning config only when hasConfig.
static func source_type_io_read_plan_state(type_byte: int, position: int, tile_is_null: bool, block_id: int, block: Variant, rotation: int, has_config_byte: int, config: Variant) -> Dictionary:
	var ops: Array = [["read_b", wrapi(type_byte, -128, 128)], ["read_i", position]]
	if tile_is_null:
		return {"ops": ops, "plan": {}, "is_null": true}
	var x: int = position >> 16
	var y: int = wrapi(position, -32768, 32768)
	if wrapi(type_byte, -128, 128) == 1:
		return {"ops": ops, "plan": {"x": x, "y": y, "breaking": true, "rotation": 0, "block": null, "config": null}, "is_null": false}
	ops.append(["read_s", wrapi(block_id, -32768, 32768)])
	ops.append(["read_b", wrapi(rotation, -128, 128)])
	ops.append(["read_b", wrapi(has_config_byte, -128, 128)])
	ops.append(["read_object_safe", config])
	var plan: Dictionary = {"x": x, "y": y, "breaking": false, "rotation": wrapi(rotation, -128, 128), "block": block, "config": null}
	if wrapi(has_config_byte, -128, 128) == 1:
		plan["config"] = config
	return {"ops": ops, "plan": plan, "is_null": false}

# TypeIO.writePlans (N2795, TypeIO.java:574-583):
# null array writes short -1 and returns; otherwise
# short length narrowed wrapi, then writePlan per
# element in visited order.
static func source_type_io_write_plans_state(is_null: bool, plans: Array) -> Dictionary:
	if is_null:
		return {"ops": [["s", -1]], "count": 0}
	var ops: Array = [["s", wrapi(plans.size(), -32768, 32768)]]
	for plan in plans:
		ops.append(["write_plan", plan])
	return {"ops": ops, "count": plans.size()}

# TypeIO.readPlans (N2819, TypeIO.java:585-600):
# short reqamount = read.s(); if(reqamount == -1)
# return null; BuildPlan[] reqs = new
# BuildPlan[reqamount]; for each: plan =
# readPlan(read); if(plan != null) reqs[i] = plan;
# return reqs;
# Frame: stream-descriptor -- -1 returns null
# before any readPlan; other negatives throw
# NegativeArraySizeException at allocation; null
# plans leave null slots. readPlan config leg is
# readObjectSafe callee-result, F1 readObject body
# NOT extracted here.
static func source_type_io_read_plans_state(reqamount: int, plans: Array) -> Dictionary:
	var ops: Array = [["read_s", reqamount]]
	if reqamount == -1:
		return {"ops": ops, "result": null, "is_null": true, "throws": false, "error": ""}
	if reqamount < 0:
		return {"ops": ops, "result": null, "is_null": false, "throws": true, "error": str(reqamount)}
	var reqs: Array = []
	reqs.resize(reqamount)
	for i in range(reqamount):
		ops.append(["read_plan", i])
		var plan: Variant = plans[i] if i < plans.size() else null
		if plan != null:
			reqs[i] = plan
	return {"ops": ops, "result": reqs, "is_null": false, "throws": false, "error": ""}

# TypeIO.writeClientPlans (N2714, TypeIO.java:602-618):
# public static void writeClientPlans(Writes write, ClientBuildPlans plans){
# if(plans == null){ write.s(0); return; }
# write.s((short)plans.size);
# for(BuildPlan plan : plans){
# if(plan.breaking) throw ...;
# write.i(Point2.pack(plan.x, plan.y));
# write.s(plan.block.id);
# if(plan.block.rotate){ write.b((byte)plan.rotation); }
# writeObject(write, validClientPlanConfig(plan.config) ? plan.config : null); } }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [[kind, narrowed_value], ...] -- there is no
# stream in GD. Java narrowing is replicated in
# GD with wrapi; Point2.pack replicates the arc
# ((short)x << 16) | ((short)y & 0xFFFF) formula.
# null plans write short 0 and return, colliding
# with an empty list on the wire. Each plan entry
# is a precomputed descriptor dict; a null plan
# throws on plan.breaking, a breaking plan throws
# the RuntimeException, and a null block throws
# on plan.block.id after the pack op -- all
# modeled as partial ops plus throws=true. The
# config op is a precomputed writeObject
# descriptor (F1-adjacent: writeObject itself is
# NOT ported here); an invalid config takes the
# ternary null branch and writes the writeObject
# null byte 0. Rotation is written only when the
# block rotates.
static func source_type_io_write_client_plans_state(is_null: bool, plans: Array) -> Dictionary:
	if is_null:
		return {"ops": [["s", 0]], "throws": false}
	var ops: Array = [["s", wrapi(plans.size(), -32768, 32768)]]
	for plan in plans:
		if plan.get("is_null", false) or plan.get("breaking", false):
			return {"ops": ops, "throws": true}
		var packed: int = (wrapi(plan.get("x", 0), -32768, 32768) << 16) | (wrapi(plan.get("y", 0), -32768, 32768) & 0xFFFF)
		ops.append(["i", wrapi(packed, -2147483648, 2147483648)])
		if plan.get("block_is_null", false):
			return {"ops": ops, "throws": true}
		ops.append(["s", wrapi(plan.get("block_id", 0), -32768, 32768)])
		if plan.get("block_rotate", false):
			ops.append(["b", wrapi(plan.get("rotation", 0), -128, 128)])
		if plan.get("config_valid", false):
			ops.append_array(plan.get("config_ops", []))
		else:
			ops.append(["b", 0])
	return {"ops": ops, "throws": false}

# TypeIO.readClientPlans(Reads) (TypeIO.java:621-641):
#     public static ClientBuildPlans readClientPlans(Reads read){
#         short amount = read.s();
#
#         if(amount == 0) return null;
#         if(amount > maxPlayerPreviewPlans) throw new RuntimeException("Too many plans: " + amount);
#
#         var result = new ClientBuildPlans();
#         result.ensureCapacity(Math.min(amount, maxPlayerPreviewPlans));
#         for(int i = 0; i < amount; i++){
#             int x = read.us();
#             int y = read.us();
#             Block block = Vars.content.block(read.us());
#             if(block == null) throw new ArcRuntimeException("Invalid block ID in block plans! Client is likely using an incorrectly configured mod.");
#             int rotation = (block.rotate ? read.b() : 0);
#             Object config = readClientPlanConfig(read);
#             BuildPlan plan = new BuildPlan(x, y, rotation, block, config);
#             result.add(plan);
#         }
#
#         return result;
#     }
# Frame: the frame supplies the already-read short
# amount, the maxPlayerPreviewPlans cap (Vars.java:107,
# 1000) and the fully decoded plan array the loop
# would have built, already read -- there is no
# stream in GD. Each entry is an {"x", "y", "block",
# "rotation", "config"} dict; the block name and the
# config value are the frame-resolved callee results
# (content.block and readClientPlanConfig, the latter
# ported in this same slice). The two Java throws are
# error envelopes, not throws (GD has no Java throw):
# amount 0 returns null plans with a null error, too
# many plans and a null block in any entry return null
# plans with the Java message. A negative amount
# returns the frame plans as-is (Java builds an empty
# list and returns it).
static func source_type_io_read_client_plans_state(amount: int, max_player_preview_plans: int, plans: Array) -> Dictionary:
	if amount == 0:
		return {"plans": null, "error": null}
	if amount > max_player_preview_plans:
		return {"plans": null, "error": "Too many plans: " + str(amount)}
	for plan in plans:
		if plan.get("block") == null:
			return {"plans": null, "error": "Invalid block ID in block plans! Client is likely using an incorrectly configured mod."}
	return {"plans": plans, "error": null}

# TypeIO.readClientPlanConfig(Reads) (TypeIO.java:643-655):
#     static @Nullable Object readClientPlanConfig(Reads read){
#         byte type = read.b();
#         return switch(type){
#             case 0 -> null;
#             case 1 -> read.i();
#             case 2 -> read.l();
#             case 3 -> read.f();
#             case 5 -> content.getByID(ContentType.all[read.b()], read.s());
#             case 10 -> read.bool();
#             case 11 -> read.d();
#             default -> throw new IllegalArgumentException("Unknown plan config object type: " + type);
#         };
#     }
# Frame: the frame supplies the already-read type
# byte and the precomputed resolved value for that
# branch (the nested readXxx calls and the
# content.getByID callee are NOT ported); type 0
# carries no value and the result is null. There
# is no case 4 -- it falls to the default throw,
# which is an error envelope here, not a throw (GD
# has no Java throw). The value is a Variant: int
# (case 1), long-as-int (case 2, GD int is 64-bit),
# float (case 3), content name (case 5), bool
# (case 10) or double-as-float (case 11).
static func source_type_io_read_client_plan_config_state(type: int, value: Variant) -> Dictionary:
	match type:
		0, 1, 2, 3, 5, 10, 11:
			return {"config": null if type == 0 else value, "error": null}
		_:
			return {"config": null, "error": "Unknown plan config object type: " + str(type)}

# TypeIO.validClientPlanConfig(Object) (TypeIO.java:658-660):
#     static boolean validClientPlanConfig(Object o){
#         return o == null || o instanceof Number || o instanceof Boolean || o instanceof Content;
#     }
# Package-private static. Frame: the four
# instanceof/null checks are precomputed as
# bools by the frame; GD only ORs them.
static func source_type_io_valid_client_plan_config_state(is_null: bool, is_number: bool, is_boolean: bool, is_content: bool) -> Dictionary:
	return {"valid": is_null or is_number or is_boolean or is_content}

# TypeIO.writeController (N2714, TypeIO.java:662-721):
# public static void writeController(Writes write, UnitController control){
# if(control instanceof Player p){ write.b(0); write.i(p.id); }
# else if(control instanceof LogicAI logic && logic.controller != null){
# write.b(3); write.i(logic.controller.pos()); }
# else if(control instanceof CommandAI ai){ write.b(9); ... }
# else if(control instanceof AssemblerAI){ write.b(5); }
# else{ write.b(2); } }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [[kind, narrowed_value], ...] -- there is no
# stream in GD. Java narrowing is replicated in
# GD with wrapi / float32 narrowing. kind tags
# the instanceof chain: player, logic, command,
# assembler, other; a null control fails every
# instanceof and takes the else tag 2, as does a
# LogicAI whose controller is null (the branch
# condition tests the controller too). CommandAI
# writes both presence bools first, then the
# target pos floats, then the attack target tag
# and pos/id, then the command id byte (-1 when
# null), then the command queue size byte and
# each kind-tagged queue entry (building 0, unit
# 1, vec2 2, anything else 3 with no payload),
# then the stance count byte and one writeStance
# byte per stance; stance_ids is the precomputed
# hasStance-filtered list in content order.
static func source_type_io_write_controller_state(kind: String, player_id: int, logic_controller_is_null: bool, logic_controller_pos: int, attack_target_is_null: bool, target_pos_is_null: bool, target_x: float, target_y: float, attack_is_building: bool, attack_pos: int, attack_unit_id: int, command_is_null: bool, command_id: int, command_queue: Array, stance_ids: Array) -> Dictionary:
	if kind == "player":
		return {"ops": [["b", 0], ["i", wrapi(player_id, -2147483648, 2147483648)]]}
	if kind == "logic" and not logic_controller_is_null:
		return {"ops": [["b", 3], ["i", wrapi(logic_controller_pos, -2147483648, 2147483648)]]}
	if kind == "command":
		var ops: Array = [["b", 9], ["bool", not attack_target_is_null], ["bool", not target_pos_is_null]]
		if not target_pos_is_null:
			ops.append(["f", PackedFloat32Array([target_x])[0]])
			ops.append(["f", PackedFloat32Array([target_y])[0]])
		if not attack_target_is_null:
			ops.append(["b", 1 if attack_is_building else 0])
			ops.append(["i", wrapi(attack_pos if attack_is_building else attack_unit_id, -2147483648, 2147483648)])
		ops.append(["b", wrapi(-1 if command_is_null else command_id, -128, 128)])
		ops.append(["b", wrapi(command_queue.size(), -128, 128)])
		for entry in command_queue:
			var entry_kind: String = entry.get("kind", "other")
			if entry_kind == "building":
				ops.append(["b", 0])
				ops.append(["i", wrapi(entry.get("pos", 0), -2147483648, 2147483648)])
			elif entry_kind == "unit":
				ops.append(["b", 1])
				ops.append(["i", wrapi(entry.get("id", 0), -2147483648, 2147483648)])
			elif entry_kind == "vec2":
				ops.append(["b", 2])
				ops.append(["f", PackedFloat32Array([entry.get("x", 0.0)])[0]])
				ops.append(["f", PackedFloat32Array([entry.get("y", 0.0)])[0]])
			else:
				ops.append(["b", 3])
		ops.append(["b", wrapi(stance_ids.size(), -128, 128)])
		for stance_id in stance_ids:
			ops.append(["b", wrapi(stance_id, -128, 128)])
		return {"ops": ops}
	if kind == "assembler":
		return {"ops": [["b", 5]]}
	return {"ops": [["b", 2]]}

# TypeIO.readController (N2849, TypeIO.java:724-823):
# stream/entity-descriptor frame confirmed by
# main thread at numbering N2849 per TypeIO
# stream precedents N2818/N2819/N2820: inputs
# are the already-read stream values plus the
# callee results (player/building/unit/command
# tokens); ops pins the exact Java read order.
# prev_kind tags prev: player/logic/command/
# assembler/ai/other/null. Type 0 returns the
# looked-up player, or prev when missing; type
# 1 discards an int and returns prev; type 3
# reuses a LogicAI prev (controller replaced,
# timer untouched) else a new LogicAI with
# controlTimer = logicControlTimeout (600) --
# world.build may be null either way. Command
# types 4/6/7/8/9 reuse a CommandAI prev else
# new: hasAttack bool read before hasPos bool,
# targetPos reused when prev had one, created
# when null, nulled when hasPos false;
# setupLastPos always runs; readAttackTarget
# reset to -1 and only the unit attack branch
# (entityType != 1, any other byte) assigns it;
# command byte only type 6+, negative id skips
# the content lookup (short-circuit) and both
# negative and unknown ids fall back to
# moveCommand; queue only type 7+ (cleared
# first, unsigned-byte length, entry kind 0
# building/1 unit skipped when lookup null, 2
# vec2, other kinds read NO payload); stances
# type 8 single, type 9 unsigned-byte count.
# Type 5 reuses an AssemblerAI prev else new.
# Any other type: new GroundAI unless prev is
# an AIController that is not LogicAI (command/
# assembler/ai prev kept; logic/player/other/
# null replaced). Missing queue/stance entries
# model a stream EOF throw: partial state kept.
static func source_type_io_read_controller_state(type_byte: int, prev_kind: String, id_or_pos: int, player: Variant, building: Variant, has_attack: bool, has_pos: bool, prev_target_pos_is_null: bool, target_x: float, target_y: float, attack_entity_type: int, attack_id_or_pos: int, attack_building: Variant, attack_unit: Variant, command_id_byte: int, command_name: Variant, queue_length: int, queue_entries: Array, stance_count: int, stance_ids: Array) -> Dictionary:
	var type_value: int = wrapi(type_byte, -128, 128)
	var id_value: int = wrapi(id_or_pos, -2147483648, 2147483648)
	var ops: Array = [["read_b", type_value]]
	var result: Dictionary = {"ops": ops, "result_kind": prev_kind, "result_is_prev": true, "controller": null, "control_timer": 0.0, "control_timer_set": false, "target_pos": null, "target_pos_created": false, "setup_last_pos": false, "read_attack_target": -1, "attack_target": null, "command": null, "command_changed": false, "command_lookup_checked": false, "command_queue": [], "queue_cleared": false, "stances": [], "stances_changed": false, "player_lookup_checked": false, "building_checked": false, "throws": false}
	if type_value == 0:
		ops.append(["read_i", id_value])
		ops.append(["player_get_by_id", id_value])
		result["player_lookup_checked"] = true
		if player != null:
			result["result_kind"] = "player"
			result["result_is_prev"] = false
		return result
	if type_value == 1:
		ops.append(["read_i", id_value])
		return result
	if type_value == 3:
		ops.append(["read_i", id_value])
		ops.append(["world_build", id_value])
		result["building_checked"] = true
		result["controller"] = building
		if prev_kind == "logic":
			return result
		result["result_kind"] = "logic"
		result["result_is_prev"] = false
		result["control_timer"] = 600.0
		result["control_timer_set"] = true
		return result
	if type_value == 4 or type_value == 6 or type_value == 7 or type_value == 8 or type_value == 9:
		result["result_kind"] = "command"
		result["result_is_prev"] = prev_kind == "command"
		ops.append(["read_bool", has_attack])
		ops.append(["read_bool", has_pos])
		if has_pos:
			var fx: float = PackedFloat32Array([target_x])[0]
			var fy: float = PackedFloat32Array([target_y])[0]
			ops.append(["read_f", fx])
			ops.append(["read_f", fy])
			result["target_pos"] = [fx, fy]
			result["target_pos_created"] = prev_target_pos_is_null
		ops.append(["setup_last_pos"])
		result["setup_last_pos"] = true
		if has_attack:
			var entity_type: int = wrapi(attack_entity_type, -128, 128)
			var attack_id: int = wrapi(attack_id_or_pos, -2147483648, 2147483648)
			ops.append(["read_b", entity_type])
			ops.append(["read_i", attack_id])
			if entity_type == 1:
				ops.append(["world_build", attack_id])
				result["building_checked"] = true
				result["attack_target"] = attack_building
			else:
				ops.append(["unit_get_by_id", attack_id])
				result["read_attack_target"] = attack_id
				result["attack_target"] = attack_unit
		if type_value >= 6:
			var command_id: int = wrapi(command_id_byte, -128, 128)
			ops.append(["read_b", command_id])
			result["command_changed"] = true
			if command_id < 0:
				result["command"] = "UnitCommand.moveCommand"
			else:
				ops.append(["unit_command", command_id])
				result["command_lookup_checked"] = true
				result["command"] = command_name if command_name != null else "UnitCommand.moveCommand"
		if type_value >= 7:
			ops.append(["command_queue_clear"])
			result["queue_cleared"] = true
			var length: int = queue_length & 0xFF
			ops.append(["read_ub", length])
			var queue: Array = []
			for i in range(length):
				if i >= queue_entries.size():
					result["command_queue"] = queue
					result["throws"] = true
					return result
				var entry: Dictionary = queue_entries[i]
				var command_type: int = wrapi(int(entry.get("command_type", 0)), -128, 128)
				ops.append(["read_b", command_type])
				if command_type == 0:
					var pos: int = wrapi(int(entry.get("pos_or_id", 0)), -2147483648, 2147483648)
					ops.append(["read_i", pos])
					ops.append(["world_build", pos])
					if entry.get("building") != null:
						queue.append(entry.get("building"))
				elif command_type == 1:
					var uid: int = wrapi(int(entry.get("pos_or_id", 0)), -2147483648, 2147483648)
					ops.append(["read_i", uid])
					ops.append(["unit_get_by_id", uid])
					if entry.get("unit") != null:
						queue.append(entry.get("unit"))
				elif command_type == 2:
					var qx: float = PackedFloat32Array([float(entry.get("x", 0.0))])[0]
					var qy: float = PackedFloat32Array([float(entry.get("y", 0.0))])[0]
					ops.append(["read_f", qx])
					ops.append(["read_f", qy])
					queue.append([qx, qy])
			result["command_queue"] = queue
		if type_value == 8:
			result["stances_changed"] = true
			if stance_ids.is_empty():
				result["throws"] = true
				return result
			ops.append(["read_stance", stance_ids[0]])
			result["stances"] = [stance_ids[0]]
		elif type_value == 9:
			result["stances_changed"] = true
			var count: int = stance_count & 0xFF
			ops.append(["read_ub", count])
			var stances: Array = []
			for i in range(count):
				if i >= stance_ids.size():
					result["stances"] = stances
					result["throws"] = true
					return result
				ops.append(["read_stance", stance_ids[i]])
				stances.append(stance_ids[i])
			result["stances"] = stances
		return result
	if type_value == 5:
		if prev_kind == "assembler":
			return result
		result["result_kind"] = "assembler"
		result["result_is_prev"] = false
		return result
	if prev_kind == "command" or prev_kind == "assembler" or prev_kind == "ai":
		return result
	result["result_kind"] = "ground"
	result["result_is_prev"] = false
	return result
# TypeIO.writeKick (N2711, TypeIO.java:825-827):
# public static void writeKick(Writes write, KickReason reason){
# write.b((byte)reason.ordinal());
# }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [["b"|"s"|"i", narrowed_value], ...] -- there
# is no stream in GD. Inputs are the precomputed
# id/ordinal/pos/rgba scalars plus is_null;
# Java narrowing ((byte) cast, write.b/s/i) is
# replicated in GD with wrapi. no null check in Java: a null reason throws NullPointerException before any op; the (byte) cast narrows the ordinal.
static func source_type_io_write_kick_state(is_null: bool, ordinal: int) -> Dictionary:
	if is_null:
		return {"ops": [], "throws": true}
	return {"ops": [["b", wrapi(ordinal, -128, 128)]], "throws": false}

# TypeIO.readKick(Reads) (TypeIO.java:829-831):
#     public static KickReason readKick(Reads read){
#         return KickReason.all[read.b()];
#     }
# KickReason.all is the enum values array
# (Packets.java:17-19); the 16 names live in
# exact enum order in the function (kick,
# clientOutdated, serverOutdated, banned,
# gameover, recentKick, nameInUse, idInUse,
# nameEmpty, customClient, serverClose, vote,
# typeMismatch, whitelist, playerLimit,
# serverRestarting) and the result is the NAME
# prefixed with "KickReason.", not the ordinal
# int (the ContentType string precedent, N2493;
# the Category name array precedent, N2599).
static func source_type_io_read_kick_state(value: int) -> Dictionary:
	var names: Array[String] = ["kick", "clientOutdated", "serverOutdated", "banned", "gameover", "recentKick", "nameInUse", "idInUse", "nameEmpty", "customClient", "serverClose", "vote", "typeMismatch", "whitelist", "playerLimit", "serverRestarting"]
	return {"kick_reason": "KickReason." + names[value]}

# TypeIO.writeMarkerControl (N2711, TypeIO.java:833-835):
# public static void writeMarkerControl(Writes write, LMarkerControl reason){
# write.b((byte)reason.ordinal());
# }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [["b"|"s"|"i", narrowed_value], ...] -- there
# is no stream in GD. Inputs are the precomputed
# id/ordinal/pos/rgba scalars plus is_null;
# Java narrowing ((byte) cast, write.b/s/i) is
# replicated in GD with wrapi. no null check in Java: a null reason throws NullPointerException before any op; the (byte) cast narrows the ordinal.
static func source_type_io_write_marker_control_state(is_null: bool, ordinal: int) -> Dictionary:
	if is_null:
		return {"ops": [], "throws": true}
	return {"ops": [["b", wrapi(ordinal, -128, 128)]], "throws": false}

# TypeIO.readMarkerControl(Reads) (TypeIO.java:837-839):
#     public static LMarkerControl readMarkerControl(Reads read){
#         return LMarkerControl.all[read.ub()];
#     }
# LMarkerControl.all is the enum values array
# (LMarkerControl.java:3-28); the 25 names live
# in exact enum order in the function (remove,
# world, minimap, autoscale, pos, endPos,
# drawLayer, color, radius, stroke, outline,
# rotation, shape, arc, flushText, fontSize,
# textHeight, textAlign, lineAlign, labelFlags,
# texture, textureSize, posi, uvi, colori) and
# the result is the NAME prefixed with
# "LMarkerControl.", not the ordinal int (the
# ContentType string precedent, N2493; the
# Category name array precedent, N2599).
static func source_type_io_read_marker_control_state(value: int) -> Dictionary:
	var names: Array[String] = ["remove", "world", "minimap", "autoscale", "pos", "endPos", "drawLayer", "color", "radius", "stroke", "outline", "rotation", "shape", "arc", "flushText", "fontSize", "textHeight", "textAlign", "lineAlign", "labelFlags", "texture", "textureSize", "posi", "uvi", "colori"]
	return {"marker_control": "LMarkerControl." + names[value]}
# TypeIO.writeRules(Writes, Rules) (N2796, TypeIO.java:841-846):
# Frame: stream-descriptor + JsonIO-callee-result
# (main thread confirmed 2026-12-16): json_string is
# the JsonIO.write(rules) result; GD writes the int
# UTF-8 byte length then the signed bytes. A null
# callee string throws on getBytes before any op.
static func source_type_io_write_rules_state(is_null: bool, json_string: String) -> Dictionary:
	if is_null:
		return {"ops": [], "throws": true}
	var bytes := json_string.to_utf8_buffer()
	var values: Array = []
	for value in bytes:
		values.append(wrapi(value, -128, 128))
	return {"ops": [["i", bytes.size()], ["bytes", values]], "throws": false}

# TypeIO.readRules(Reads) (N2796, TypeIO.java:848-854):
# Frame: length is the already-read int; length over
# 100000 throws before reading bytes (100000 passes);
# negative length throws on the byte array alloc;
# else UTF-8 decode and echo the JsonIO.read result.
static func source_type_io_read_rules_state(length: int, bytes: PackedByteArray, parsed: Variant) -> Dictionary:
	if length > 100000:
		return {"throws": true, "message": "Rules too long", "string": "", "result": null}
	if length < 0:
		return {"throws": true, "message": str(length), "string": "", "result": null}
	return {"throws": false, "message": "", "string": bytes.get_string_from_utf8(), "result": parsed}

# TypeIO.writeObjectives(Writes, MapObjectives) (N2796, TypeIO.java:856-861):
# Frame: same shape as writeRules with the
# JsonIO.write(executor) callee-result string.
static func source_type_io_write_objectives_state(is_null: bool, json_string: String) -> Dictionary:
	if is_null:
		return {"ops": [], "throws": true}
	var bytes := json_string.to_utf8_buffer()
	var values: Array = []
	for value in bytes:
		values.append(wrapi(value, -128, 128))
	return {"ops": [["i", bytes.size()], ["bytes", values]], "throws": false}

# TypeIO.readObjectives(Reads) (N2796, TypeIO.java:863-868):
# Frame: length at or over 60000 throws with the
# length appended (60000 itself throws, unlike
# readRules); negative length throws on alloc.
static func source_type_io_read_objectives_state(length: int, bytes: PackedByteArray, parsed: Variant) -> Dictionary:
	if length >= 60000:
		return {"throws": true, "message": "Objectives bytes too long: " + str(length), "string": "", "result": null}
	if length < 0:
		return {"throws": true, "message": str(length), "string": "", "result": null}
	return {"throws": false, "message": "", "string": bytes.get_string_from_utf8(), "result": parsed}

# TypeIO.writeObjectiveMarker(Writes, ObjectiveMarker) (N2796, TypeIO.java:870-875):
# Frame: same shape as writeRules with the
# JsonIO.json.toJson(marker, ...) callee string.
static func source_type_io_write_objective_marker_state(is_null: bool, json_string: String) -> Dictionary:
	if is_null:
		return {"ops": [], "throws": true}
	var bytes := json_string.to_utf8_buffer()
	var values: Array = []
	for value in bytes:
		values.append(wrapi(value, -128, 128))
	return {"ops": [["i", bytes.size()], ["bytes", values]], "throws": false}

# TypeIO.readObjectiveMarker(Reads) (N2796, TypeIO.java:877-882):
# Frame: length over maxByteArraySize (40000) throws
# (40000 passes); negative length throws on alloc.
static func source_type_io_read_objective_marker_state(length: int, bytes: PackedByteArray, parsed: Variant) -> Dictionary:
	if length > 40000:
		return {"throws": true, "message": "Objective marker too long", "string": "", "result": null}
	if length < 0:
		return {"throws": true, "message": str(length), "string": "", "result": null}
	return {"throws": false, "message": "", "string": bytes.get_string_from_utf8(), "result": parsed}

# TypeIO.writeVecNullable (N2712, TypeIO.java:884-891):
# public static void writeVecNullable(Writes write, @Nullable Vec2 v){
# if(v == null){ write.f(Float.NaN); write.f(Float.NaN); }
# else{ write.f(v.x); write.f(v.y); } }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [[kind, narrowed_value], ...] -- there is no
# stream in GD. Java narrowing is replicated in
# GD with wrapi / float32 narrowing.
# null writes two f ops of Float.NaN (the
# readVecNullable sentinel); non-null writes
# f v.x then f v.y, each narrowed to float32
# as the Java float fields hold. A non-null
# vec with a NaN component writes NaN
# faithfully, indistinguishable from null.
static func source_type_io_write_vec_nullable_state(is_null: bool, x: float, y: float) -> Dictionary:
	if is_null:
		return {"ops": [["f", NAN], ["f", NAN]]}
	return {"ops": [["f", PackedFloat32Array([x])[0]], ["f", PackedFloat32Array([y])[0]]]}

# TypeIO.readVecNullable(Reads) (TypeIO.java:894-897):
#     public static @Nullable Vec2 readVecNullable(Reads read){
#         float x = read.f(), y = read.f();
#         return Float.isNaN(x) || Float.isNaN(y) ? null : new Vec2(x, y);
#     }
# Frame: the frame supplies the two already-read
# floats; GD returns {"vec": null} when either
# is NaN, else {"vec": {"x", "y"}} -- the same
# dict shape readVec2 returns, carried under
# the "vec" key (the readContent precedent:
# nullable content rides inside the envelope
# as a Variant value). The draft says
# "Nullable Vec3 (flag byte + 3 floats)"; the
# pinned upstream body is a Vec2 with a NaN
# sentinel on two floats.
static func source_type_io_read_vec_nullable_state(fx: float, fy: float) -> Dictionary:
	return {"vec": null if is_nan(fx) or is_nan(fy) else {"x": fx, "y": fy}}

# TypeIO.writeVec2 (N2712, TypeIO.java:899-906):
# public static void writeVec2(Writes write, Vec2 v){
# if(v == null){ write.f(0); write.f(0); }
# else{ write.f(v.x); write.f(v.y); } }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [[kind, narrowed_value], ...] -- there is no
# stream in GD. Java narrowing is replicated in
# GD with wrapi / float32 narrowing.
# null writes two f ops of 0 (the int literal
# widens to float 0.0), colliding with a
# non-null zero vec on the wire, faithfully;
# non-null writes f v.x then f v.y, each
# narrowed to float32 as the Java float
# fields hold.
static func source_type_io_write_vec2_state(is_null: bool, x: float, y: float) -> Dictionary:
	if is_null:
		return {"ops": [["f", 0.0], ["f", 0.0]]}
	return {"ops": [["f", PackedFloat32Array([x])[0]], ["f", PackedFloat32Array([y])[0]]]}

# TypeIO.readVec2(Reads, Vec2) (TypeIO.java:909-910):
#     public static Vec2 readVec2(Reads read, Vec2 base){
#         return base.set(read.f(), read.f());
#     }
# Vec2.set replaces both components with the
# read values, so the base components are
# carried for frame fidelity and the result is
# exactly the two read floats.
static func source_type_io_read_vec2_vec2_state(base_x: float, base_y: float, fx: float, fy: float) -> Dictionary:
	return {"x": fx, "y": fy}

# TypeIO.readVec2(Reads) (TypeIO.java:913-914):
#     public static Vec2 readVec2(Reads read){
#         return new Vec2(read.f(), read.f());
#     }
static func source_type_io_read_vec2_state(fx: float, fy: float) -> Dictionary:
	return {"x": fx, "y": fy}

# TypeIO.writeStatus (N2713, TypeIO.java:917-941):
# public static void writeStatus(Writes write, StatusEntry entry){
# write.s(entry.effect.id); write.f(entry.time);
# if(entry.effect.dynamic){
# write.b((entry.damageMultiplier != 1f ? (1 << 0) : 0) |
# (entry.healthMultiplier != 1f ? (1 << 1) : 0) |
# (entry.speedMultiplier != 1f ? (1 << 2) : 0) |
# (entry.reloadMultiplier != 1f ? (1 << 3) : 0) |
# (entry.buildSpeedMultiplier != 1f ? (1 << 4) : 0) |
# (entry.dragMultiplier != 1f ? (1 << 5) : 0) |
# (entry.armorOverride >= 0f ? (1 << 6) : 0));
# if(entry.damageMultiplier != 1f) write.f(entry.damageMultiplier);
# ... same pattern health/speed/reload/buildSpeed/drag ...
# if(entry.armorOverride >= 0f) write.f(entry.armorOverride); } }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [[kind, narrowed_value], ...] -- there is no
# stream in GD. Java narrowing is replicated in
# GD with wrapi / float32 narrowing.
# no null check: a null entry or null effect
# throws on entry.effect.id before any op,
# modeled as ops=[] plus throws=true.
# Otherwise short effect id then float time;
# only when dynamic, a flag byte then the
# flagged floats in flag order. Boundaries are
# faithful: a multiplier of exactly 1 clears
# its bit, NaN sets it, armor_override of
# exactly 0 (and negative zero) sets bit 6.
# Effect id narrows to signed short; floats
# narrow to float32.
static func source_type_io_write_status_state(is_null: bool, effect_is_null: bool, effect_id: int, time: float, dynamic: bool, damage_multiplier: float, health_multiplier: float, speed_multiplier: float, reload_multiplier: float, build_speed_multiplier: float, drag_multiplier: float, armor_override: float) -> Dictionary:
	if is_null or effect_is_null:
		return {"ops": [], "throws": true}
	var ops: Array = [["s", wrapi(effect_id, -32768, 32768)], ["f", PackedFloat32Array([time])[0]]]
	if dynamic:
		var flags: int = 0
		if damage_multiplier != 1.0:
			flags |= 1 << 0
		if health_multiplier != 1.0:
			flags |= 1 << 1
		if speed_multiplier != 1.0:
			flags |= 1 << 2
		if reload_multiplier != 1.0:
			flags |= 1 << 3
		if build_speed_multiplier != 1.0:
			flags |= 1 << 4
		if drag_multiplier != 1.0:
			flags |= 1 << 5
		if armor_override >= 0.0:
			flags |= 1 << 6
		ops.append(["b", flags])
		if damage_multiplier != 1.0:
			ops.append(["f", PackedFloat32Array([damage_multiplier])[0]])
		if health_multiplier != 1.0:
			ops.append(["f", PackedFloat32Array([health_multiplier])[0]])
		if speed_multiplier != 1.0:
			ops.append(["f", PackedFloat32Array([speed_multiplier])[0]])
		if reload_multiplier != 1.0:
			ops.append(["f", PackedFloat32Array([reload_multiplier])[0]])
		if build_speed_multiplier != 1.0:
			ops.append(["f", PackedFloat32Array([build_speed_multiplier])[0]])
		if drag_multiplier != 1.0:
			ops.append(["f", PackedFloat32Array([drag_multiplier])[0]])
		if armor_override >= 0.0:
			ops.append(["f", PackedFloat32Array([armor_override])[0]])
	return {"ops": ops, "throws": false}

# TypeIO.readStatus(Reads) (TypeIO.java:944-964):
#     public static StatusEntry readStatus(Reads read){
#         short id = read.s();
#         float time = read.f();
#         StatusEntry result = new StatusEntry().set(content.getByID(ContentType.status, id), time);
#         if(result.effect.dynamic){
#             int flags = read.ub();
#             if((flags & (1 << 0)) != 0) result.damageMultiplier = read.f();
#             if((flags & (1 << 1)) != 0) result.healthMultiplier = read.f();
#             if((flags & (1 << 2)) != 0) result.speedMultiplier = read.f();
#             if((flags & (1 << 3)) != 0) result.reloadMultiplier = read.f();
#             if((flags & (1 << 4)) != 0) result.buildSpeedMultiplier = read.f();
#             if((flags & (1 << 5)) != 0) result.dragMultiplier = read.f();
#             if((flags & (1 << 6)) != 0) result.armorOverride = read.f();
#         }
#         return result;
#     }
# Frame: the frame supplies the resolved status
# name (the A1 readContent callee), the time,
# the dynamic flag, the flags byte, and the
# seven multiplier values in flag order, all
# precomputed. GD applies a multiplier only
# when the effect is dynamic AND its flag bit
# is set; otherwise the StatusEntry default
# (1.0, armor -1.0).
static func source_type_io_read_status_state(effect_name: Variant, time: float, dynamic: bool, flags: int, damage_multiplier: float, health_multiplier: float, speed_multiplier: float, reload_multiplier: float, build_speed_multiplier: float, drag_multiplier: float, armor_override: float) -> Dictionary:
	return {
		"effect": effect_name,
		"time": time,
		"damage_multiplier": damage_multiplier if dynamic and (flags & 1) != 0 else 1.0,
		"health_multiplier": health_multiplier if dynamic and (flags & 2) != 0 else 1.0,
		"speed_multiplier": speed_multiplier if dynamic and (flags & 4) != 0 else 1.0,
		"reload_multiplier": reload_multiplier if dynamic and (flags & 8) != 0 else 1.0,
		"build_speed_multiplier": build_speed_multiplier if dynamic and (flags & 16) != 0 else 1.0,
		"drag_multiplier": drag_multiplier if dynamic and (flags & 32) != 0 else 1.0,
		"armor_override": armor_override if dynamic and (flags & 64) != 0 else -1.0,
	}

# TypeIO.writeItems (N2713, TypeIO.java:966-969):
# public static void writeItems(Writes write, ItemStack stack){
# writeItem(write, stack.item); write.i(stack.amount); }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [[kind, narrowed_value], ...] -- there is no
# stream in GD. Java narrowing is replicated in
# GD with wrapi / float32 narrowing.
# no null check on the stack: a null stack
# throws on stack.item before any op, modeled
# as ops=[] plus throws=true. A non-null stack
# delegates to writeItem (ported N2712): a null
# item writes short -1, colliding with item id
# -1 faithfully; then amount as int. Item id
# narrows to signed short, amount to signed
# 32-bit.
static func source_type_io_write_items_state(is_null: bool, item_is_null: bool, item_id: int, amount: int) -> Dictionary:
	if is_null:
		return {"ops": [], "throws": true}
	return {"ops": [["s", -1 if item_is_null else wrapi(item_id, -32768, 32768)], ["i", wrapi(amount, -2147483648, 2147483648)]], "throws": false}

# TypeIO.readItems(Reads, ItemStack) (TypeIO.java:971-972):
#     public static ItemStack readItems(Reads read, ItemStack stack){
#         return stack.set(readItem(read), read.i());
#     }
# ItemStack.set replaces item and amount, so
# the target stack contents are carried for
# frame fidelity and never reach the result.
# The item is the content name the frame
# resolved from readItem(read).
static func source_type_io_read_items_item_stack_state(item: String, amount: int, stack_item: String, stack_amount: int) -> Dictionary:
	return {"item": item, "amount": amount}

# TypeIO.readItems(Reads) (TypeIO.java:975-976):
#     public static ItemStack readItems(Reads read){
#         return new ItemStack(readItem(read), read.i());
#     }
static func source_type_io_read_items_state(item: String, amount: int) -> Dictionary:
	return {"item": item, "amount": amount}

# TypeIO.writeItemStacks (N2713, TypeIO.java:979-984):
# public static void writeItemStacks(Writes write, ItemStack[] stacks){
# write.s(stacks.length);
# for(ItemStack stack : stacks){ writeItems(write, stack); } }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [[kind, narrowed_value], ...] -- there is no
# stream in GD. Java narrowing is replicated in
# GD with wrapi / float32 narrowing.
# no null check on the array: a null array
# throws on stacks.length before any op,
# modeled as ops=[] plus throws=true. The
# length prefix narrows to signed short while
# every element still rides; each element
# delegates to writeItems (this slice): a null
# element throws mid-stream after the length
# prefix and prior elements, modeled as the
# partial ops plus throws=true.
static func source_type_io_write_item_stacks_state(is_null: bool, stacks: Array) -> Dictionary:
	if is_null:
		return {"ops": [], "throws": true}
	var ops: Array = [["s", wrapi(stacks.size(), -32768, 32768)]]
	for stack in stacks:
		if stack.get("is_null", false):
			return {"ops": ops, "throws": true}
		ops.append(["s", -1 if stack.get("item_is_null", false) else wrapi(stack.get("item_id", 0), -32768, 32768)])
		ops.append(["i", wrapi(stack.get("amount", 0), -2147483648, 2147483648)])
	return {"ops": ops, "throws": false}

# TypeIO.readItemStacks(Reads) (TypeIO.java:986-992):
#     public static ItemStack[] readItemStacks(Reads read){
#         short count = read.s();
#         ItemStack[] stacks = new ItemStack[count];
#         for(int i = 0; i < count; i++)
#             stacks[i] = readItems(read);
#         return stacks;
#     }
# Frame: the frame supplies the already-read
# short count and the fully decoded ItemStack
# array the nested readItems calls would have
# produced, already read. Each entry is a
# readItems(Reads) result dict {"item", "amount"}.
static func source_type_io_read_item_stacks_state(count: int, stacks: Array) -> Dictionary:
	return {"stacks": stacks}

# TypeIO.writeLiquidStacks (N2713, TypeIO.java:994-1000):
# public static void writeLiquidStacks(Writes write, LiquidStack[] stacks){
# write.s(stacks.length);
# for(LiquidStack stack : stacks){
# writeLiquid(write, stack.liquid); write.f(stack.amount); } }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [[kind, narrowed_value], ...] -- there is no
# stream in GD. Java narrowing is replicated in
# GD with wrapi / float32 narrowing.
# no null check on the array: a null array
# throws on stacks.length before any op,
# modeled as ops=[] plus throws=true. The
# length prefix narrows to signed short; each
# element delegates to writeLiquid (ported
# N2712: a null liquid writes short -1) then
# amount as float32. A null element throws
# mid-stream after the length prefix and prior
# elements, modeled as the partial ops plus
# throws=true.
static func source_type_io_write_liquid_stacks_state(is_null: bool, stacks: Array) -> Dictionary:
	if is_null:
		return {"ops": [], "throws": true}
	var ops: Array = [["s", wrapi(stacks.size(), -32768, 32768)]]
	for stack in stacks:
		if stack.get("is_null", false):
			return {"ops": ops, "throws": true}
		ops.append(["s", -1 if stack.get("liquid_is_null", false) else wrapi(stack.get("liquid_id", 0), -32768, 32768)])
		ops.append(["f", PackedFloat32Array([stack.get("amount", 0.0)])[0]])
	return {"ops": ops, "throws": false}

# TypeIO.readLiquidStacks(Reads) (TypeIO.java:1002-1010):
#     public static LiquidStack[] readLiquidStacks(Reads read){
#         short count = read.s();
#         LiquidStack[] stacks = new LiquidStack[count];
#         for(int i = 0; i < count; i++){
#             Liquid liquid = readLiquid(read);
#             stacks[i] = new LiquidStack(liquid, read.f());
#         }
#         return stacks;
#     }
# Frame: the frame supplies the already-read
# short count and the fully decoded LiquidStack
# array the nested readLiquid calls would have
# produced, already read. Each entry is a
# {"liquid", "amount"} dict; the liquid name is
# the A1 readLiquid callee's resolved name.
static func source_type_io_read_liquid_stacks_state(count: int, stacks: Array) -> Dictionary:
	return {"stacks": stacks}

# TypeIO.writeTeam (N2711, TypeIO.java:1012-1014):
# public static void writeTeam(Writes write, Team team){
# write.b(team == null ? 0 : team.id);
# }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [["b"|"s"|"i", narrowed_value], ...] -- there
# is no stream in GD. Inputs are the precomputed
# id/ordinal/pos/rgba scalars plus is_null;
# Java narrowing ((byte) cast, write.b/s/i) is
# replicated in GD with wrapi. null writes byte 0, colliding with a non-null team id 0 on the wire, faithfully.
static func source_type_io_write_team_state(is_null: bool, team_id: int) -> Dictionary:
	return {"ops": [["b", wrapi(0 if is_null else team_id, -128, 128)]]}

# TypeIO.readTeam(Reads) (TypeIO.java:1016-1017):
#     public static Team readTeam(Reads read){
#         return Team.get(read.b());
#     }
# Team.get(id) is the team with that id; this
# frame carries a team by its id.
static func source_type_io_read_team_state(team_id: int) -> Dictionary:
	return {"team": team_id}

# TypeIO.writeAction (N2711, TypeIO.java:1020-1022):
# public static void writeAction(Writes write, AdminAction reason){
# write.b((byte)reason.ordinal());
# }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [["b"|"s"|"i", narrowed_value], ...] -- there
# is no stream in GD. Inputs are the precomputed
# id/ordinal/pos/rgba scalars plus is_null;
# Java narrowing ((byte) cast, write.b/s/i) is
# replicated in GD with wrapi. no null check in Java: a null reason throws NullPointerException before any op; the (byte) cast narrows the ordinal.
static func source_type_io_write_action_state(is_null: bool, ordinal: int) -> Dictionary:
	if is_null:
		return {"ops": [], "throws": true}
	return {"ops": [["b", wrapi(ordinal, -128, 128)]], "throws": false}

# TypeIO.readAction(Reads) (TypeIO.java:1024-1025):
#     public static AdminAction readAction(Reads read){
#         return AdminAction.all[read.b()];
#     }
# AdminAction.all is the enum values array;
# this frame carries the constant by its
# ordinal.
static func source_type_io_read_action_state(action_index: int) -> Dictionary:
	return {"action": action_index}

# TypeIO.writeUnitType (N2711, TypeIO.java:1028-1030):
# public static void writeUnitType(Writes write, UnitType effect){
# write.s(effect.id);
# }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [["b"|"s"|"i", narrowed_value], ...] -- there
# is no stream in GD. Inputs are the precomputed
# id/ordinal/pos/rgba scalars plus is_null;
# Java narrowing ((byte) cast, write.b/s/i) is
# replicated in GD with wrapi. no null check in Java (the parameter is even named effect, a copy-paste artifact kept in the exact_expr): a null type throws before any op; ids narrow to signed short.
static func source_type_io_write_unit_type_state(is_null: bool, unit_type_id: int) -> Dictionary:
	if is_null:
		return {"ops": [], "throws": true}
	return {"ops": [["s", wrapi(unit_type_id, -32768, 32768)]], "throws": false}

# TypeIO.readUnitType(Reads) (TypeIO.java:1032-1033):
#     public static UnitType readUnitType(Reads read){
#         return content.getByID(ContentType.unit, read.s());
#     }
# This frame carries content by its id; the
# getByID mapper/fallback semantics belong to
# the callee slice (N2551) and are not copied.
static func source_type_io_read_unit_type_state(unit_id: int) -> Dictionary:
	return {"unit_type": unit_id}

# TypeIO.writeEffect (N2711, TypeIO.java:1036-1038):
# public static void writeEffect(Writes write, Effect effect){
# write.s(effect.id);
# }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [["b"|"s"|"i", narrowed_value], ...] -- there
# is no stream in GD. Inputs are the precomputed
# id/ordinal/pos/rgba scalars plus is_null;
# Java narrowing ((byte) cast, write.b/s/i) is
# replicated in GD with wrapi. no null check in Java: a null effect throws before any op; ids narrow to signed short.
static func source_type_io_write_effect_state(is_null: bool, effect_id: int) -> Dictionary:
	if is_null:
		return {"ops": [], "throws": true}
	return {"ops": [["s", wrapi(effect_id, -32768, 32768)]], "throws": false}

# TypeIO.readEffect(Reads) (TypeIO.java:1040-1041):
#     public static Effect readEffect(Reads read){
#         return Effect.get(read.us());
#     }
# Effect.get(id) is the effect with that id;
# this frame carries an effect by its id.
static func source_type_io_read_effect_state(effect_id: int) -> Dictionary:
	return {"effect": effect_id}

# TypeIO.writeColor (N2711, TypeIO.java:1044-1046):
# public static void writeColor(Writes write, Color color){
# write.i(color.rgba());
# }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [["b"|"s"|"i", narrowed_value], ...] -- there
# is no stream in GD. Inputs are the precomputed
# id/ordinal/pos/rgba scalars plus is_null;
# Java narrowing ((byte) cast, write.b/s/i) is
# replicated in GD with wrapi. no null check in Java: a null color throws before any op; rgba is the precomputed color.rgba() int.
static func source_type_io_write_color_state(is_null: bool, rgba: int) -> Dictionary:
	if is_null:
		return {"ops": [], "throws": true}
	return {"ops": [["i", wrapi(rgba, -2147483648, 2147483648)]], "throws": false}

# TypeIO.readColor(Reads) (TypeIO.java:1048-1049):
#     public static Color readColor(Reads read){
#         return new Color(read.i());
#     }
# The arc Color(int) constructor decodes the
# packed rgba8888 int (arc Color.rgba8888):
# r from bits 24-31, g from bits 16-23, b from
# bits 8-15, a from bits 0-7, each divided by
# 255. Masking after the shift is bit-identical
# for the low 32 bits.
static func source_type_io_read_color_state(rgba: int) -> Dictionary:
	return {"r": float((rgba >> 24) & 0xff) / 255.0, "g": float((rgba >> 16) & 0xff) / 255.0, "b": float((rgba >> 8) & 0xff) / 255.0, "a": float(rgba & 0xff) / 255.0}

# TypeIO.readColor(Reads, Color) (TypeIO.java:1052-1053):
#     public static Color readColor(Reads read, Color color){
#         return color.set(read.i());
#     }
# Color.set(int) delegates to rgba8888(int), so
# the decode is identical to the plain overload
# and the target color channels are carried
# for frame fidelity only.
static func source_type_io_read_color_color_state(rgba: int, cr: float, cg: float, cb: float, ca: float) -> Dictionary:
	return {"r": float((rgba >> 24) & 0xff) / 255.0, "g": float((rgba >> 16) & 0xff) / 255.0, "b": float((rgba >> 8) & 0xff) / 255.0, "a": float(rgba & 0xff) / 255.0}

# TypeIO.writeIntSeq (N2713, TypeIO.java:1056-1061):
# public static void writeIntSeq(Writes write, IntSeq seq){
# write.i(seq.size);
# for(int i = 0; i < seq.size; i++){ write.i(seq.items[i]); } }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [[kind, narrowed_value], ...] -- there is no
# stream in GD. Java narrowing is replicated in
# GD with wrapi / float32 narrowing.
# no null check: a null seq throws on seq.size
# before any op, modeled as ops=[] plus
# throws=true. The size prefix is a full int
# (no short narrowing, unlike the stack
# arrays); the loop writes the first size
# backing elements, each narrowed to signed
# 32-bit. Size past the backing array throws
# mid-stream, modeled as partial ops plus
# throws=true; negative size writes only the
# prefix.
static func source_type_io_write_int_seq_state(is_null: bool, size: int, items: Array) -> Dictionary:
	if is_null:
		return {"ops": [], "throws": true}
	var ops: Array = [["i", wrapi(size, -2147483648, 2147483648)]]
	var i: int = 0
	while i < size:
		if i >= items.size():
			return {"ops": ops, "throws": true}
		ops.append(["i", wrapi(items[i], -2147483648, 2147483648)])
		i += 1
	return {"ops": ops, "throws": false}

# TypeIO.readIntSeq(Reads) (TypeIO.java:1063-1071):
#     public static IntSeq readIntSeq(Reads read){
#         int size = read.i();
#         IntSeq result = new IntSeq(size);
#         for(int i = 0; i < size; i++){
#             result.items[i] = read.i();
#         }
#         result.size = size;
#         return result;
#     }
# Frame: the frame supplies the already-read
# int size and the fully decoded int array the
# Reads stream would have produced, already
# read. Java builds a fresh IntSeq of that
# size, fills items, then sets size; the GD
# result carries both size and items.
static func source_type_io_read_int_seq_state(size: int, items: Array) -> Dictionary:
	return {"size": size, "items": items}

# TypeIO.writeContent (N2711, TypeIO.java:1073-1076):
# public static void writeContent(Writes write, Content cont){
# write.b(cont.getContentType().ordinal());
# write.s(cont.id);
# }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [["b"|"s"|"i", narrowed_value], ...] -- there
# is no stream in GD. Inputs are the precomputed
# id/ordinal/pos/rgba scalars plus is_null;
# Java narrowing ((byte) cast, write.b/s/i) is
# replicated in GD with wrapi. two ops in Java order: byte content-type ordinal then short id; no null check, a null content throws on getContentType() before any op.
static func source_type_io_write_content_state(is_null: bool, type_ordinal: int, content_id: int) -> Dictionary:
	if is_null:
		return {"ops": [], "throws": true}
	return {"ops": [["b", wrapi(type_ordinal, -128, 128)], ["s", wrapi(content_id, -32768, 32768)]], "throws": false}

# TypeIO.readContent(Reads) (TypeIO.java:1078-1081):
#     public static Content readContent(Reads read){
#         byte id = read.b();
#         return content.getByID(ContentType.all[id], read.s());
#     }
# Frame: the frame supplies the already-read
# type byte as `type_ordinal`, the already-read
# short as `content_id`, and the content name
# the frame resolved from
# content.getByID(ContentType.all[id], read.s())
# (the callee is NOT ported by this slice).
# The ordinal and id are carried for frame
# fidelity; the result is exactly the resolved
# content name (null when the id is unknown).
static func source_type_io_read_content_state(type_ordinal: int, content_id: int, content_name: Variant) -> Dictionary:
	return {"content": content_name}

# TypeIO.writeLiquid (N2712, TypeIO.java:1083-1085):
# public static void writeLiquid(Writes write, Liquid liquid){
# write.s(liquid == null ? -1 : liquid.id); }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [[kind, narrowed_value], ...] -- there is no
# stream in GD. Java narrowing is replicated in
# GD with wrapi / float32 narrowing.
# null writes short -1, colliding with a
# non-null id of -1 on the wire, faithfully;
# ids narrow to signed short.
static func source_type_io_write_liquid_state(is_null: bool, liquid_id: int) -> Dictionary:
	return {"ops": [["s", wrapi(-1 if is_null else liquid_id, -32768, 32768)]]}

# TypeIO.readLiquid(Reads) (TypeIO.java:1087-1090):
#     public static Liquid readLiquid(Reads read){
#         short id = read.s();
#         return id == -1 ? null : content.liquid(id);
#     }
# Frame: the same -1 sentinel shape as
# readBlock (TypeIO.java:468-471); the callee
# content.liquid(id) is NOT ported by this
# slice, the frame supplies the resolved name.
static func source_type_io_read_liquid_state(id: int, liquid_name: Variant) -> Dictionary:
	return {"liquid": null if id == -1 else liquid_name}

# TypeIO.writeBulletType (N2712, TypeIO.java:1092-1094):
# public static void writeBulletType(Writes write, BulletType type){
# write.s(type.id); }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [[kind, narrowed_value], ...] -- there is no
# stream in GD. Java narrowing is replicated in
# GD with wrapi / float32 narrowing.
# no null check in Java: a null type throws
# NullPointerException before any op, modeled
# as ops=[] plus throws=true; ids narrow to
# signed short.
static func source_type_io_write_bullet_type_state(is_null: bool, bullet_type_id: int) -> Dictionary:
	if is_null:
		return {"ops": [], "throws": true}
	return {"ops": [["s", wrapi(bullet_type_id, -32768, 32768)]], "throws": false}

# TypeIO.readBulletType(Reads) (TypeIO.java:1096-1097):
#     public static BulletType readBulletType(Reads read){
#         return content.getByID(ContentType.bullet, read.s());
#     }
# Same delegate shape as readUnitType with the
# type fixed to ContentType.bullet (ordinal 3).
static func source_type_io_read_bullet_type_state(bullet_id: int) -> Dictionary:
	return {"bullet_type": bullet_id}

# TypeIO.writeItem (N2712, TypeIO.java:1100-1102):
# public static void writeItem(Writes write, Item item){
# write.s(item == null ? -1 : item.id); }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [[kind, narrowed_value], ...] -- there is no
# stream in GD. Java narrowing is replicated in
# GD with wrapi / float32 narrowing.
# null writes short -1, colliding with a
# non-null id of -1 on the wire, faithfully;
# ids narrow to signed short.
static func source_type_io_write_item_state(is_null: bool, item_id: int) -> Dictionary:
	return {"ops": [["s", wrapi(-1 if is_null else item_id, -32768, 32768)]]}

# TypeIO.readItem(Reads) (TypeIO.java:1104-1107):
#     public static Item readItem(Reads read){
#         short id = read.s();
#         return id == -1 ? null : content.item(id);
#     }
# Frame: the same -1 sentinel shape as
# readBlock (TypeIO.java:468-471); the callee
# content.item(id) is NOT ported by this
# slice, the frame supplies the resolved name.
# NOT the plural readItems(Reads) ported by
# N2611 (TypeIO.java:975-976, the array
# version) -- a different method with a
# different jm.
static func source_type_io_read_item_state(id: int, item_name: Variant) -> Dictionary:
	return {"item": null if id == -1 else item_name}

# TypeIO.writeSound (N2712, TypeIO.java:1110-1112):
# public static void writeSound(Writes write, Sound sound){
# write.s(Sounds.getSoundId(sound)); }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [[kind, narrowed_value], ...] -- there is no
# stream in GD. Java narrowing is replicated in
# GD with wrapi / float32 narrowing.
# Sounds.getSoundId is NOT ported by this
# slice (generated Sounds class); the frame
# supplies its result precomputed as
# sound_id, so there is no is_null input --
# whatever id the callee returns for a null
# or modded sound rides through. The id
# narrows to signed short.
static func source_type_io_write_sound_state(sound_id: int) -> Dictionary:
	return {"ops": [["s", wrapi(sound_id, -32768, 32768)]]}

# TypeIO.readSound(Reads) (TypeIO.java:1114-1115):
#     public static Sound readSound(Reads read){
#         return Sounds.getSound(read.s());
#     }
# A pure lookup -- nothing is played. This
# frame carries the sound by the name the
# frame resolved from Sounds.getSound.
static func source_type_io_read_sound_state(sound_name: String) -> Dictionary:
	return {"sound": sound_name}

# TypeIO.writeWeather (N2712, TypeIO.java:1118-1120):
# public static void writeWeather(Writes write, Weather item){
# write.s(item == null ? -1 : item.id); }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [[kind, narrowed_value], ...] -- there is no
# stream in GD. Java narrowing is replicated in
# GD with wrapi / float32 narrowing.
# the Java parameter is named item. null
# writes short -1, colliding with a non-null
# id of -1 on the wire, faithfully; ids
# narrow to signed short.
static func source_type_io_write_weather_state(is_null: bool, weather_id: int) -> Dictionary:
	return {"ops": [["s", wrapi(-1 if is_null else weather_id, -32768, 32768)]]}

# TypeIO.readWeather(Reads) (TypeIO.java:1122-1125):
#     public static Weather readWeather(Reads read){
#         short id = read.s();
#         return id == -1 ? null : content.getByID(ContentType.weather, id);
#     }
# Frame: the same -1 sentinel shape as
# readBlock (TypeIO.java:468-471); the callee
# content.getByID(ContentType.weather, id) is
# NOT ported by this slice, the frame supplies
# the resolved name.
static func source_type_io_read_weather_state(id: int, weather_name: Variant) -> Dictionary:
	return {"weather": null if id == -1 else weather_name}

# TypeIO.writeString(Writes, String) (N2712, TypeIO.java:1127-1133):
# public static void writeString(Writes write, String string){
# if(string != null){ write.b(1); write.str(string); }
# else{ write.b(0); } }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [[kind, narrowed_value], ...] -- there is no
# stream in GD. Java narrowing is replicated in
# GD with wrapi / float32 narrowing.
# null writes only the flag byte 0; non-null
# writes flag byte 1 then the str op (arc
# Writes.str is DataOutput.writeUTF -- the
# op-list carries the string itself). An
# empty string is non-null: flag 1 plus an
# empty str op.
static func source_type_io_write_string_state(is_null: bool, text: String) -> Dictionary:
	if is_null:
		return {"ops": [["b", 0]]}
	return {"ops": [["b", 1], ["str", text]]}

# TypeIO.readString(Reads) (TypeIO.java:1136-1143):
#     public static String readString(Reads read){
#         byte exists = read.b();
#         if(exists != 0){
#             return read.str();
#         }else{
#             return null;
#         }
#     }
# Frame: the frame supplies the already-read
# exists byte (read.b()) and the string
# read.str() would return, precomputed --
# there is no stream in GD. exists == 0
# means "no string" and the result is null.
static func source_type_io_read_string_state(exists: int, text: Variant) -> Dictionary:
	return {"string": null if exists == 0 else text}

# TypeIO.writeString(ByteBuffer, String) (N2712, TypeIO.java:1145-1152):
# public static void writeString(ByteBuffer write, String string){
# if(string != null){ byte[] bytes = string.getBytes(charset);
# write.putShort((short)bytes.length); write.put(bytes); }
# else{ write.putShort((short)-1); } }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [[kind, narrowed_value], ...] -- there is no
# stream in GD. Java narrowing is replicated in
# GD with wrapi / float32 narrowing.
# null writes only short -1; non-null writes
# the UTF-8 BYTE length (Vars.charset is
# UTF-8) narrowed to signed short, then the
# bytes op of unsigned byte values. GD
# computes the UTF-8 encoding itself; the
# length is a byte count, not a char count,
# and truncates past 32767 bytes while all
# bytes still ride in the op.
static func source_type_io_write_string_byte_buffer_state(is_null: bool, text: String) -> Dictionary:
	if is_null:
		return {"ops": [["s", -1]]}
	var bytes := text.to_utf8_buffer()
	var values: Array = []
	for value in bytes:
		values.append(value)
	return {"ops": [["s", wrapi(bytes.size(), -32768, 32768)], ["bytes", values]]}

# TypeIO.readString(ByteBuffer) (TypeIO.java:1155-1164):
#     public static String readString(ByteBuffer read){
#         short slength = read.getShort();
#         if(slength != -1){
#             byte[] bytes = new byte[slength];
#             read.get(bytes);
#             return new String(bytes, charset);
#         }else{
#             return null;
#         }
#     }
# Frame: the frame supplies the already-read
# short length and the slength bytes the
# ByteBuffer would have produced, already
# read -- there is no stream in GD. -1 means
# "no string" and the result is null; otherwise
# the bytes decode as UTF-8 (Vars.charset is
# UTF-8, Vars.java:75). NOT a twin of
# NetworkIO.readString: different length
# semantics (short vs unsigned byte) and a
# different class/file.
static func source_type_io_read_string_byte_buffer_state(slength: int, bytes: PackedByteArray) -> Dictionary:
	return {"string": null if slength == -1 else bytes.get_string_from_utf8()}

# TypeIO.writeBytes (N2712, TypeIO.java:1166-1169):
# public static void writeBytes(Writes write, byte[] bytes){
# write.s((short)bytes.length); write.b(bytes); }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [[kind, narrowed_value], ...] -- there is no
# stream in GD. Java narrowing is replicated in
# GD with wrapi / float32 narrowing.
# no null check in Java: a null array throws
# NullPointerException on bytes.length before
# any op, modeled as ops=[] plus throws=true.
# The length prefix narrows to signed short
# (truncates past 32767) while every byte
# still rides in the bytes op; each element
# narrows to signed byte.
static func source_type_io_write_bytes_state(is_null: bool, bytes: Array) -> Dictionary:
	if is_null:
		return {"ops": [], "throws": true}
	var values: Array = []
	for value in bytes:
		values.append(wrapi(value, -128, 128))
	return {"ops": [["s", wrapi(bytes.size(), -32768, 32768)], ["bytes", values]], "throws": false}

# TypeIO.readBytes(Reads) (TypeIO.java:1171-1174):
#     public static byte[] readBytes(Reads read){
#         short length = read.s();
#         return read.b(new byte[length]);
#     }
# Frame: the frame supplies the already-read
# short length and the bytes the Reads stream
# would have produced, already read -- there
# is no stream in GD. Java fills a fresh
# byte[length] array and returns it; the GD
# result is exactly the frame's bytes. The
# length is carried for frame fidelity.
static func source_type_io_read_bytes_state(length: int, bytes: PackedByteArray) -> Dictionary:
	return {"bytes": bytes}

# TypeIO.writeInts (N2712, TypeIO.java:1176-1180):
# public static void writeInts(Writes write, int[] ints){
# write.s((short)ints.length);
# for(int i : ints){ write.i(i); } }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [[kind, narrowed_value], ...] -- there is no
# stream in GD. Java narrowing is replicated in
# GD with wrapi / float32 narrowing.
# no null check in Java: a null array throws
# NullPointerException on ints.length before
# any op, modeled as ops=[] plus throws=true.
# The length prefix narrows to signed short
# (truncates past 32767) while every element
# still gets its own i op narrowed to signed
# 32-bit, in array order.
static func source_type_io_write_ints_state(is_null: bool, ints: Array) -> Dictionary:
	if is_null:
		return {"ops": [], "throws": true}
	var ops: Array = [["s", wrapi(ints.size(), -32768, 32768)]]
	for value in ints:
		ops.append(["i", wrapi(value, -2147483648, 2147483648)])
	return {"ops": ops, "throws": false}

# TypeIO.readInts(Reads) (TypeIO.java:1183-1190):
#     public static int[] readInts(Reads read){
#         short length = read.s();
#         int[] out = new int[length];
#         for(int i = 0; i < length; i++){
#             out[i] = read.i();
#         }
#         return out;
#     }
# Frame: the frame supplies the already-read
# short length and the ints the Reads stream
# would have produced (one read.i() per
# slot), already read -- there is no stream
# in GD. GD int is 64-bit; frame values stay
# inside the Java int32 range.
static func source_type_io_read_ints_state(length: int, ints: Array) -> Dictionary:
	return {"ints": ints}

# TypeIO.writeShorts (N2712, TypeIO.java:1192-1196):
# public static void writeShorts(Writes write, short[] ints){
# write.s((short)ints.length);
# for(short i : ints){ write.s(i); } }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [[kind, narrowed_value], ...] -- there is no
# stream in GD. Java narrowing is replicated in
# GD with wrapi / float32 narrowing.
# the Java parameter is named ints. No null
# check in Java: a null array throws
# NullPointerException on ints.length before
# any op, modeled as ops=[] plus throws=true.
# The length prefix narrows to signed short
# (truncates past 32767) while every element
# still gets its own s op narrowed to signed
# short, in array order.
static func source_type_io_write_shorts_state(is_null: bool, shorts: Array) -> Dictionary:
	if is_null:
		return {"ops": [], "throws": true}
	var ops: Array = [["s", wrapi(shorts.size(), -32768, 32768)]]
	for value in shorts:
		ops.append(["s", wrapi(value, -32768, 32768)])
	return {"ops": ops, "throws": false}

# TypeIO.readShorts(Reads) (TypeIO.java:1199-1206):
#     public static short[] readShorts(Reads read){
#         short length = read.s();
#         short[] out = new short[length];
#         for(int i = 0; i < length; i++){
#             out[i] = read.s();
#         }
#         return out;
#     }
# Frame: the frame supplies the already-read
# short length and the shorts the Reads stream
# would have produced (one read.s() per
# slot), already read -- there is no stream
# in GD. GD int is 64-bit; frame values stay
# inside the Java int16 range (-32768..32767).
static func source_type_io_read_shorts_state(length: int, shorts: Array) -> Dictionary:
	return {"shorts": shorts}

# TypeIO.writeTraceInfo (N2731, TypeIO.java:1208-1219):
# public static void writeTraceInfo(Writes write, TraceInfo trace){
# writeString(write, trace.ip);
# writeString(write, trace.uuid);
# writeString(write, trace.locale);
# write.b(trace.modded ? (byte)1 : 0);
# write.b(trace.mobile ? (byte)1 : 0);
# write.i(trace.timesJoined);
# write.i(trace.timesKicked);
# writeStrings(write, trace.ips, 12);
# writeStrings(write, trace.names, 12); }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [[kind, narrowed_value], ...] -- there is no
# stream in GD. Java narrowing is replicated in
# GD with wrapi / float32 narrowing.
# no null check in Java: a null trace throws
# NullPointerException on trace.ip before any
# op, modeled as ops=[] plus throws=true. The
# three strings go through writeString (null
# writes flag byte 0, non-null flag 1 plus the
# str op), then the modded/mobile bytes, the
# two counters narrowed to signed 32-bit, and
# ips/names capped at 12 entries each by the
# writeStrings maxLen overload of this slice.
# A null ips or names array throws mid-stream
# after the earlier ops: partial ops plus
# throws=true.
static func source_type_io_write_trace_info_state(is_null: bool, ip: Variant, uuid: Variant, locale: Variant, modded: bool, mobile: bool, times_joined: int, times_kicked: int, ips_is_null: bool, ips: Array, names_is_null: bool, names: Array) -> Dictionary:
	if is_null:
		return {"ops": [], "throws": true}
	var ops: Array = []
	for text in [ip, uuid, locale]:
		if text == null:
			ops.append(["b", 0])
		else:
			ops.append(["b", 1])
			ops.append(["str", text])
	ops.append(["b", 1 if modded else 0])
	ops.append(["b", 1 if mobile else 0])
	ops.append(["i", wrapi(times_joined, -2147483648, 2147483648)])
	ops.append(["i", wrapi(times_kicked, -2147483648, 2147483648)])
	var ips_result: Dictionary = source_type_io_write_strings_max_len_state(ips_is_null, ips, 12)
	ops.append_array(ips_result.get("ops"))
	if ips_result.get("throws"):
		return {"ops": ops, "throws": true}
	var names_result: Dictionary = source_type_io_write_strings_max_len_state(names_is_null, names, 12)
	ops.append_array(names_result.get("ops"))
	return {"ops": ops, "throws": names_result.get("throws")}

# TypeIO.readTraceInfo(Reads) (TypeIO.java:1221-1222):
#     public static TraceInfo readTraceInfo(Reads read){
#         return new TraceInfo(readString(read), readString(read), readString(read), read.b() == 1, read.b() == 1, read.i(), read.i(), readStrings(read), readStrings(read));
#     }
# Field names and order follow the real
# TraceInfo class (Administration.java:657-672):
# ip, uuid, locale, modded, mobile,
# timesJoined, timesKicked, ips, names. The
# two byte == 1 comparisons are precomputed
# into real bools by the frame.
static func source_type_io_read_trace_info_state(ip: String, uuid: String, locale: String, modded: bool, mobile: bool, times_joined: int, times_kicked: int, ips: Array, names: Array) -> Dictionary:
	return {"ip": ip, "uuid": uuid, "locale": locale, "modded": modded, "mobile": mobile, "times_joined": times_joined, "times_kicked": times_kicked, "ips": ips, "names": names}

# TypeIO.writeStrings maxLen overload (N2731,
# TypeIO.java:1225-1230):
# public static void writeStrings(Writes write, String[] strings, int maxLen){
# write.b(Math.min(strings.length, maxLen));
# for(int i = 0; i < Math.min(strings.length, maxLen); i++){
# writeString(write, strings[i]); } }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [[kind, narrowed_value], ...] -- there is no
# stream in GD. Java narrowing is replicated in
# GD with wrapi / float32 narrowing.
# no null check in Java: a null array throws
# NullPointerException on strings.length
# before any op, modeled as ops=[] plus
# throws=true. Only the first min(length,
# maxLen) entries write, each through
# writeString (a null element writes flag byte
# 0, it does not throw). The count byte narrows
# to signed byte, so a cap past 127 truncates
# while every capped entry still writes; a
# negative maxLen writes just the negative
# count byte and no entries.
static func source_type_io_write_strings_max_len_state(is_null: bool, strings: Array, max_len: int) -> Dictionary:
	if is_null:
		return {"ops": [], "throws": true}
	var count: int = mini(strings.size(), max_len)
	var ops: Array = [["b", wrapi(count, -128, 128)]]
	for i in range(count):
		if strings[i] == null:
			ops.append(["b", 0])
		else:
			ops.append(["b", 1])
			ops.append(["str", strings[i]])
	return {"ops": ops, "throws": false}

# TypeIO.writeStrings (N2731, TypeIO.java:1232-1237):
# public static void writeStrings(Writes write, String[] strings){
# write.b(strings.length);
# for(String s : strings){
# writeString(write, s); } }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [[kind, narrowed_value], ...] -- there is no
# stream in GD. Java narrowing is replicated in
# GD with wrapi / float32 narrowing.
# no null check in Java: a null array throws
# NullPointerException on strings.length
# before any op, modeled as ops=[] plus
# throws=true. The length byte narrows to
# signed byte (truncates past 127) while every
# entry still writes through writeString (a
# null element writes flag byte 0, it does not
# throw; an empty string writes flag 1 plus an
# empty str op).
static func source_type_io_write_strings_state(is_null: bool, strings: Array) -> Dictionary:
	if is_null:
		return {"ops": [], "throws": true}
	var ops: Array = [["b", wrapi(strings.size(), -128, 128)]]
	for text in strings:
		if text == null:
			ops.append(["b", 0])
		else:
			ops.append(["b", 1])
			ops.append(["str", text])
	return {"ops": ops, "throws": false}

# TypeIO.readStrings(Reads) (TypeIO.java:1239-1246):
#     public static String[] readStrings(Reads read){
#         int length = read.ub();
#         var result = new String[length];
#         for(int j = 0; j < length; j++){
#             result[j] = readString(read);
#         }
#         return result;
#     }
# Frame: the frame supplies the already-read
# unsigned byte length and the fully decoded
# string array the nested readString calls
# would have produced, already read. Each cell
# is a readString(Reads) result of the B1
# slice, so a null cell is a legitimate value.
static func source_type_io_read_strings_state(length: int, strings: Array) -> Dictionary:
	return {"strings": strings}

# TypeIO.writeStringArray (N2731, TypeIO.java:1249-1257):
# public static void writeStringArray(Writes write, String[][] strings){
# write.b(strings.length);
# for(String[] string : strings){
# write.b(string.length);
# for(String s : string){
# writeString(write, s); } } }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [[kind, narrowed_value], ...] -- there is no
# stream in GD. Java narrowing is replicated in
# GD with wrapi / float32 narrowing.
# no null check in Java: a null outer array
# throws NullPointerException on strings.length
# before any op, modeled as ops=[] plus
# throws=true. Outer and inner length bytes
# narrow to signed byte (truncate past 127)
# while every row and entry still writes; a
# null row throws mid-stream on string.length
# after the earlier rows: partial ops plus
# throws=true. A null entry writes flag byte 0
# through writeString, it does not throw.
static func source_type_io_write_string_array_state(is_null: bool, strings: Array) -> Dictionary:
	if is_null:
		return {"ops": [], "throws": true}
	var ops: Array = [["b", wrapi(strings.size(), -128, 128)]]
	for row in strings:
		if row == null:
			return {"ops": ops, "throws": true}
		ops.append(["b", wrapi(row.size(), -128, 128)])
		for text in row:
			if text == null:
				ops.append(["b", 0])
			else:
				ops.append(["b", 1])
				ops.append(["str", text])
	return {"ops": ops, "throws": false}

# TypeIO.readStringArray(Reads) (TypeIO.java:1259-1271):
#     public static String[][] readStringArray(Reads read){
#         int rows = read.ub();
#
#         String[][] strings = new String[rows][];
#         for(int i = 0; i < rows; i++){
#             int columns = read.ub();
#             strings[i] = new String[columns];
#             for(int j = 0; j < columns; j++){
#                 strings[i][j] = readString(read);
#             }
#         }
#         return strings;
#     }
# Frame: the frame supplies the already-read
# row count and the fully decoded 2D string
# array the Reads stream would have produced,
# already read -- there is no stream in GD.
# Each cell is a readString(Reads) result of
# this same slice, so a null cell is a
# legitimate value. The readTraceInfo
# precedent (N2611) does the same: its Java
# body calls readString three times, yet the
# GD function takes ip/uuid/locale precomputed.
static func source_type_io_read_string_array_state(rows: int, strings: Array) -> Dictionary:
	return {"strings": strings}

# TypeIO.writeStringData (N2712, TypeIO.java:1273-1280):
# public static void writeStringData(DataOutput buffer, String string) throws IOException{
# if(string != null){ byte[] bytes = string.getBytes(charset);
# buffer.writeShort((short)bytes.length); buffer.write(bytes); }
# else{ buffer.writeShort((short)-1); } }
# Frame: op-list descriptor (main-thread
# approved write-frame, 2026-12-12): GD returns
# the ordered write ops Java would perform as
# [[kind, narrowed_value], ...] -- there is no
# stream in GD. Java narrowing is replicated in
# GD with wrapi / float32 narrowing.
# null writes only short -1; non-null writes
# the UTF-8 BYTE length (Vars.charset is
# UTF-8) narrowed to signed short, then the
# bytes op of unsigned byte values. GD
# computes the UTF-8 encoding itself. The
# declared IOException belongs to the real
# DataOutput stream and is not modeled.
static func source_type_io_write_string_data_state(is_null: bool, text: String) -> Dictionary:
	if is_null:
		return {"ops": [["s", -1]]}
	var bytes := text.to_utf8_buffer()
	var values: Array = []
	for value in bytes:
		values.append(value)
	return {"ops": [["s", wrapi(bytes.size(), -32768, 32768)], ["bytes", values]]}

# TypeIO.readStringData(DataInput) (N2655, TypeIO.java:1283-1292):
#     public static String readStringData(DataInput buffer) throws IOException{
#         short slength = buffer.readShort();
#         if(slength != -1){
#             byte[] bytes = new byte[slength];
#             buffer.readFully(bytes);
#             return new String(bytes, charset);
#         }else{
#             return null;
#         }
#     }
# Frame: the GD function receives the already-read
# short length and the slength bytes the DataInput
# would have produced, already read -- there is no
# stream in GD. The -1 sentinel means null, otherwise
# the bytes decode as UTF-8 (Vars.charset is UTF-8,
# Vars.java:75). Same shape as readString(ByteBuffer)
# (N2652) but from a DataInput, not a ByteBuffer.
# Third of the four N2655 bundled methods
# (TypeIO.java:1283), between readStringArray
# (TypeIO.java:1259) and BuildingBox (TypeIO.java:1328)
# in Java order.
static func source_type_io_read_string_data_state(slength: int, bytes: PackedByteArray) -> Dictionary:
	return {"string": null if slength == -1 else bytes.get_string_from_utf8()}

# TypeIO.BuildingBox.unbox() (N2819,
# TypeIO.java:1323-1325): return world.build(pos);
# Frame: descriptor -- every pos looked up, no
# sentinel check.
static func source_type_io_building_box_unbox_state(pos: int, building: Variant) -> Dictionary:
	return {"ops": [["world_build", pos]], "result": building}

# TypeIO.BuildingBox.toString() (N2644, TypeIO.java:1328-1331):
#     public String toString(){
#         return "BuildingBox{" +
#         "pos=" + pos +
#         '}';
#     }
# Frame: pure concatenation of the precomputed pos int.
# First of the two TypeIO box toStrings, in Java order
# (BuildingBox 1328 before UnitBox 1349). The boxes differ:
# BuildingBox prints pos, UnitBox prints id -- do not copy
# the wrong field (draft B11 trap).
static func source_building_box_to_string_state(pos: int) -> Dictionary:
	return {"to_string": "BuildingBox{pos=" + str(pos) + "}"}

# TypeIO.UnitBox.unbox() (N2819,
# TypeIO.java:1344-1346):
# return Groups.unit.getByID(id);
# Frame: descriptor -- every id looked up, no
# sentinel check.
static func source_type_io_unit_box_unbox_state(id: int, unit: Variant) -> Dictionary:
	return {"ops": [["groups_unit_get_by_id", id]], "result": unit}

# TypeIO.UnitBox.toString() (N2644, TypeIO.java:1349-1352):
#     public String toString(){
#         return "UnitBox{" +
#         "id=" + id +
#         '}';
#     }
# Frame: pure concatenation of the precomputed id int.
# Second of the two TypeIO box toStrings, after BuildingBox
# in Java order.
static func source_unit_box_to_string_state(id: int) -> Dictionary:
	return {"to_string": "UnitBox{id=" + str(id) + "}"}

# MapIO.isImage(Fi) (N2698, MapIO.java:24-35):
#     public static boolean isImage(Fi file){
#         try(InputStream stream = file.read(32)){
#             for(int i1 : pngHeader){
#                 if(stream.read() != i1){
#                     return false;
#                 }
#             }
#             return true;
#         }catch(IOException e){
#             return false;
#         }
#     }
# Frame: first_bytes is the precomputed first
# stream bytes (stream.read() values; a missing
# byte models the -1 at EOF, which mismatches
# every header byte) and io_exception the
# precomputed IOException flag. GD compares
# against pngHeader in Java order; extra bytes
# past the header are never read. Before
# colorFor (208) in Java order.
static func source_map_io_is_image_state(first_bytes: Array, io_exception: bool) -> Dictionary:
	if io_exception:
		return {"is_image": false}
	var png_header: Array = [0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A]
	for i in range(png_header.size()):
		var byte: int = int(first_bytes[i]) if i < first_bytes.size() else -1
		if byte != int(png_header[i]):
			return {"is_image": false}
	return {"is_image": true}

# MapIO.createMap(Fi, boolean) (N2761, MapIO.java:37-47):
# Pixmap-frame confirmed by main thread at numbering
# (2026-12-14). Header/version/tags descriptor: stream
# reads precomputed (version, save-writer presence, meta
# tags, Version.build); GD builds the unknown-version
# throw message verbatim and parses width/height with
# StringMap.getInt semantics (missing/invalid -> 0).
# Tags kept by identity on the Map descriptor.
static func source_map_io_create_map_state(file: String, custom: bool, version: int, save_writer_present: bool, tags: Dictionary, build: int) -> Dictionary:
	if not save_writer_present:
		return {"throws": true, "message": "Unknown save version: " + str(version) + ". Are you trying to load a save from a newer version?", "map": {}}
	var width_text: String = str(tags.get("width", ""))
	var height_text: String = str(tags.get("height", ""))
	var map: Dictionary = {"file": file, "width": int(width_text) if width_text.is_valid_int() else 0, "height": int(height_text) if height_text.is_valid_int() else 0, "tags": tags, "custom": custom, "version": version, "build": build}
	return {"throws": false, "message": "", "map": map}

# MapIO.writeMap(Fi, Map) (N2761, MapIO.java:49-51):
# pure delegate to the embed sibling with embed=true
# verbatim. Pixmap-frame confirmed 2026-12-14.
static func source_map_io_write_map_state(file: String, tags: Dictionary, write_throws: bool, error_message: String) -> Dictionary:
	return source_map_io_write_map_embed_state(file, tags, true, write_throws, error_message)

# MapIO.writeMap(Fi, Map, boolean) (N2761,
# MapIO.java:54-63): SaveOptions descriptor
# {extra_tags by identity, embed_assets} plus a
# save_io_write descriptor op; a precomputed write
# failure is wrapped (throws + cause message, no ops).
# Pixmap-frame confirmed 2026-12-14.
static func source_map_io_write_map_embed_state(file: String, tags: Dictionary, embed: bool, write_throws: bool, error_message: String) -> Dictionary:
	if write_throws:
		return {"throws": true, "message": error_message, "options": {}, "ops": []}
	var options: Dictionary = {"extra_tags": tags, "embed_assets": embed}
	return {"throws": false, "message": "", "options": options, "ops": [{"op": "save_io_write", "file": file}]}

# MapIO.loadMap(Map) (N2761, MapIO.java:65-67):
# delegate descriptor op; the SaveIO.load sibling
# (research C8-37 SLOT-C1) is not yet ported, so GD
# emits save_io_load carrying map.file verbatim.
# Pixmap-frame confirmed 2026-12-14.
static func source_map_io_load_map_state(file: String) -> Dictionary:
	return {"ops": [{"op": "save_io_load", "file": file}]}

# MapIO.loadMap(Map, WorldContext) (N2763,
# MapIO.java:69-71): delegate descriptor op carrying
# map.file and the context by identity (null kept).
# Distinct overload from loadMap(Map) in N2761.
static func source_map_io_load_map_context_state(file: String, context: Variant) -> Dictionary:
	return {"ops": [{"op": "save_io_load", "file": file, "context": context}]}

# MapIO.generatePreview(Map) (N2773,
# MapIO.java:73-188): spawns/teams reset first, then
# stream header/version/region descriptor ops;
# unknown version builds the throw message verbatim.
# CachedTile/WorldContext anonymous bodies are not
# ported: per-tile callback results arrive precomputed
# as events (create/set_block/building/tile_data) and
# GD applies the Java branch conditions, spawn/team
# bookkeeping and y-flip grid arithmetic verbatim.
# Pixmap-frame confirmed by main thread at numbering
# 2026-12-14 (B4 N2761 precedent).
static func source_map_io_generate_preview_map_state(width: int, height: int, version: int, save_writer_present: bool, events: Array) -> Dictionary:
	var spawns: int = 0
	var teams: Array = []
	var ops: Array = ["read_header"]
	if not save_writer_present:
		ops.append("set_temporary_mapper_null")
		return {"throws": true, "message": "Unknown save version: " + str(version) + ". Are you trying to load a save from a newer version?", "ops": ops, "spawns": spawns, "teams": teams, "pixmap": {}}
	ops.append("read_region:meta")
	var floors: Array = []
	var walls: Array = []
	floors.resize(width * height)
	walls.resize(width * height)
	for i in range(floors.size()):
		floors[i] = 0
		walls[i] = 0
	var black: int = 255
	var shade: int = 127 << 24
	if version >= 12:
		ops.append("skip_chunk")
	ops.append("read_region:content")
	if version == 11:
		ops.append("skip_chunk")
	ops.append("read_region:preview_map")
	for event in events:
		var x: int = int(event.get("x", 0))
		var y: int = int(event.get("y", 0))
		var kind: String = str(event.get("kind", ""))
		if kind == "create":
			if int(event.get("overlay_id", 0)) != 0:
				floors[x + (height - 1 - y) * width] = int(event.get("overlay_color", 0))
			else:
				floors[x + (height - 1 - y) * width] = int(event.get("floor_color", 0))
			if event.get("overlay_is_spawn", false):
				spawns += 1
		elif kind == "set_block":
			var c: int = int(event.get("color", 0))
			if c != black:
				walls[x + (height - 1 - y) * width] = c
				if height - y < height:
					floors[x + (height - y) * width] = shade
		elif kind == "building":
			var size: int = int(event.get("size", 1))
			var offset: int = -(size - 1) / 2
			for dx in range(size):
				for dy in range(size):
					var drawx: int = x + dx + offset
					var drawy: int = y + dy + offset
					if drawx >= 0 and drawx < width and drawy >= 0 and drawy < height:
						walls[drawx + (height - 1 - drawy) * width] = int(event.get("team_color", 0))
			if event.get("is_core", false) and not teams.has(int(event.get("team_id", 0))):
				teams.append(int(event.get("team_id", 0)))
		elif kind == "tile_data":
			if not event.get("block_synthetic", false) and not event.get("block_is_air", false):
				if int(event.get("block_minimap_color", 0)) != 0:
					walls[x + (height - 1 - y) * width] = int(event.get("block_minimap_color", 0))
			elif not event.get("has_overlay", false) and event.get("block_is_air", false):
				if int(event.get("floor_minimap_color", 0)) != 0:
					floors[x + (height - 1 - y) * width] = int(event.get("floor_minimap_color", 0))
	for i in range(floors.size()):
		if int(walls[i]) != 0:
			floors[i] = walls[i]
	ops.append("draw_walls")
	ops.append("dispose_walls")
	ops.append("set_temporary_mapper_null")
	return {"throws": false, "message": "", "ops": ops, "spawns": spawns, "teams": teams, "pixmap": {"width": width, "height": height, "pixels": floors}}

# MapIO.generatePreview(Tiles) (N2761,
# MapIO.java:190-206): pixmap descriptor grid of int
# colors; minimapColor/colorFor results precomputed
# per tile; GD applies the Java branch conditions
# verbatim, x-outer/y-inner loop, y-flip rows.
# Pixmap-frame confirmed 2026-12-14.
static func source_map_io_generate_preview_tiles_state(width: int, height: int, tiles: Array) -> Dictionary:
	var pixels: Array = []
	pixels.resize(width * height)
	for i in range(pixels.size()):
		pixels[i] = 0
	var visited: Array = []
	for x in range(width):
		for y in range(height):
			var tile: Dictionary = tiles[x + y * width]
			visited.append([x, y])
			var color: int = 0
			if not tile.get("block_synthetic", false) and not tile.get("block_is_air", false):
				color = int(tile.get("block_minimap_color", 0))
			elif tile.get("overlay_is_air", false) and tile.get("block_is_air", false):
				color = int(tile.get("floor_minimap_color", 0))
			if color == 0:
				color = int(tile.get("color_for_result", 0))
			pixels[x + (height - 1 - y) * width] = color
	return {"pixmap": {"width": width, "height": height, "pixels": pixels}, "visited": visited}

# MapIO.colorFor(Block, Block, Block, Team) (N2655, MapIO.java:208-213):
#     public static int colorFor(Block wall, Block floor, Block overlay, Team team){
#         if(wall.synthetic()){
#             return team.color.rgba();
#         }
#         return (((Floor)overlay).wallOre ? overlay.mapColor : wall.solid ? wall.mapColor : !overlay.useColor ? floor.mapColor : overlay.mapColor).rgba();
#     }
# Frame: every block property the ternary chain reads
# is precomputed -- the wall synthetic flag, the team
# color rgba, the overlay wallOre/useColor flags and
# map color, the wall solid flag and map color, the
# floor map color. GD only applies the Java ternary
# chain (right-associative) to those precomputed rgba
# ints; no live Block/Team is read. The overlay is a
# Floor in Java (cast), so wallOre/useColor are Floor
# fields. First MapIO function in the io home
# (SourceTypeIOState.gd holds no other MapIO function
# yet), so it sits after the last TypeIO function
# (UnitBox) at the end of the file. Fourth of the
# four N2655 bundled methods (MapIO.java:208).
static func source_map_io_color_for_state(wall_synthetic: bool, team_color_rgba: int, overlay_wall_ore: bool, overlay_map_color: int, wall_solid: bool, wall_map_color: int, overlay_use_color: bool, floor_map_color: int) -> Dictionary:
	if wall_synthetic:
		return {"color": team_color_rgba}
	var picked: int = overlay_map_color if overlay_wall_ore else (wall_map_color if wall_solid else (floor_map_color if not overlay_use_color else overlay_map_color))
	return {"color": picked}

# MapIO.writeImage(Tiles) (N2761, MapIO.java:215-224):
# pixmap descriptor grid of int colors; mapColor rgba
# precomputed per tile; GD applies the hasColor /
# hasBuilding condition verbatim, Tiles iteration
# order, y-flip rows. After colorFor in Java order.
# Pixmap-frame confirmed 2026-12-14.
static func source_map_io_write_image_state(width: int, height: int, tiles: Array) -> Dictionary:
	var pixels: Array = []
	pixels.resize(width * height)
	for i in range(pixels.size()):
		pixels[i] = 0
	var visited: Array = []
	for tile in tiles:
		visited.append([int(tile.get("x", 0)), int(tile.get("y", 0))])
		var color: int = int(tile.get("block_map_color", 0)) if tile.get("block_has_color", false) and not tile.get("block_has_building", false) else int(tile.get("floor_map_color", 0))
		pixels[int(tile.get("x", 0)) + (height - 1 - int(tile.get("y", 0))) * width] = color
	return {"pixmap": {"width": width, "height": height, "pixels": pixels}, "visited": visited}

# MapIO.readImage(Pixmap, Tiles) (N2773,
# MapIO.java:226-251): pixmap descriptor grid plus
# ColorMapper.get result precomputed per color; GD
# applies the hasBuilding skip and the overlay/floor/
# multiblock/block branches verbatim in Tiles order,
# y-flip color get, then the stone-default second
# pass. Pixmap-frame confirmed by main thread at
# numbering 2026-12-14 (B4 N2761 precedent).
static func source_map_io_read_image_state(width: int, height: int, pixels: Array, tiles: Array, block_by_color: Dictionary) -> Dictionary:
	var ops: Array = []
	var visited: Array = []
	var out_tiles: Array = []
	for tile in tiles:
		var x: int = int(tile.get("x", 0))
		var y: int = int(tile.get("y", 0))
		var color: int = int(pixels[x + (height - 1 - y) * width])
		visited.append([x, y, color])
		var block: Dictionary = block_by_color.get(color, {})
		var out_tile: Dictionary = tile.duplicate()
		if not block.get("has_building", false):
			if block.get("is_overlay", false):
				ops.append({"op": "set_overlay", "x": x, "y": y, "block": str(block.get("name", ""))})
			elif block.get("is_floor", false):
				ops.append({"op": "set_floor", "x": x, "y": y, "block": str(block.get("name", ""))})
				out_tile["floor"] = str(block.get("name", ""))
			elif block.get("is_multiblock", false):
				ops.append({"op": "set_block", "x": x, "y": y, "block": str(block.get("name", "")), "team": "derelict", "rotation": 0})
			else:
				ops.append({"op": "set_block", "x": x, "y": y, "block": str(block.get("name", ""))})
		out_tiles.append(out_tile)
	for out_tile in out_tiles:
		if str(out_tile.get("floor", "")) == "air":
			out_tile["floor"] = "stone"
			ops.append({"op": "set_floor", "x": int(out_tile.get("x", 0)), "y": int(out_tile.get("y", 0)), "block": "stone"})
	return {"ops": ops, "tiles": out_tiles, "visited": visited}
