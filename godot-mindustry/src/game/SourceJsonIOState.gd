extends RefCounted
class_name SourceJsonIOState

# JsonIO family (N2861, research C8-42 SLOT-A1 -- first JsonIO slice, Tier A).
# Frame F2 JsonIO-string (approved by Lasthope 2026-12-21): GD recreates the
# delegate semantics and JSON text handling (io.anuke. stripping, null throws,
# classTag dual registration, CustomJson base-object order); arc Json callee
# results (toJson/fromJson/readValue/prettyPrint bytes) arrive as descriptors.
# JsonIO.copy(T) is twin-register (original owner N2505). Java order below.

# JsonIO.writeBytes(Object,Class<?>,DataOutputStream) -- stem json_io_write_bytes.
static func source_json_io_write_bytes_state(value: Variant, value_class: String, element_type: Variant, output: String, written: String) -> Dictionary:
	var known_type: Variant = null if value == null else value_class
	return {"ops": [["set_writer", "UBJsonWriter", output], ["write_value", value, known_type, element_type]], "known_type": known_type, "writer": "UBJsonWriter", "written": written, "completed": true}

# JsonIO.readBytes(Class<T>,Class<?>,DataInputStream) -- stem json_io_read_bytes.
static func source_json_io_read_bytes_state(type: String, element_type: Variant, input: String, parsed: Variant) -> Dictionary:
	return {"ops": [["parse_wihout_closing", "UBJsonReader", input], ["read_value", type, element_type]], "result": parsed, "reader": "UBJsonReader", "completed": true}

# JsonIO.write(Object) -- stem json_io_write.
static func source_json_io_write_state(object: Variant, object_class: String, json_text: String) -> Dictionary:
	if object == null:
		return {"ops": [], "result": null, "error": "NullPointerException", "completed": false}
	return {"ops": [["to_json", object, object_class]], "result": json_text, "error": "", "completed": true}

# JsonIO.copy(T,T) -- stem json_io_copy_to_dest.
static func source_json_io_copy_to_dest_state(object: Variant, dest: Variant) -> Dictionary:
	var result: Variant = dest
	var copied: Array = []
	if object is Dictionary and dest is Dictionary:
		result = dest.duplicate(true)
		for key in object.keys():
			result[key] = object[key]
			copied.append(key)
	return {"ops": [["copy_fields", object, dest]], "result": result, "copied_fields": copied, "completed": true}

# JsonIO.copy(T) -- stem json_io_copy.
static func source_json_io_copy_state(object: Variant, object_class: String, json_text: String, parsed: Variant) -> Dictionary:
	if object == null:
		return {"ops": [], "result": null, "error": "NullPointerException", "completed": false}
	var stripped: String = json_text.replace("io.anuke.", "")
	return {"ops": [["write", object], ["read", object_class, stripped]], "result": parsed, "error": "", "completed": true}

# JsonIO.read(Class<T>,String) -- stem json_io_read_string.
static func source_json_io_read_string_state(type: String, string: Variant, parsed: Variant) -> Dictionary:
	if string == null:
		return {"ops": [], "stripped": null, "result": null, "error": "NullPointerException", "completed": false}
	var stripped: String = str(string).replace("io.anuke.", "")
	return {"ops": [["from_json", type, stripped]], "stripped": stripped, "result": parsed, "error": "", "completed": true}

# JsonIO.read(Class<T>,T,String) -- stem json_io_read_base_string.
static func source_json_io_read_base_string_state(type: String, base: Variant, string: Variant, parsed: Variant) -> Dictionary:
	if string == null:
		return {"ops": [], "stripped": null, "result": null, "error": "NullPointerException", "completed": false}
	var stripped: String = str(string).replace("io.anuke.", "")
	return {"ops": [["from_base_json", "jsonBase", type, base, stripped]], "stripped": stripped, "result": parsed, "error": "", "completed": true}

# JsonIO.print(String) -- stem json_io_print.
static func source_json_io_print_state(in_text: Variant, pretty: Variant) -> Dictionary:
	return {"ops": [["pretty_print", in_text]], "result": pretty, "completed": true}

# JsonIO.classTag(String,Class<?>) -- stem json_io_class_tag.
static func source_json_io_class_tag_state(tag: String, type: String) -> Dictionary:
	return {"ops": [["json", "add_class_tag", tag, type], ["jsonBase", "add_class_tag", tag, type]], "registered_on": ["json", "jsonBase"], "completed": true}

# JsonIO.CustomJson.fromJson(Class<T>,String) -- stem json_io_custom_json_from_json.
static func source_json_io_custom_json_from_json_state(type: String, json_text: Variant, parsed: Variant) -> Dictionary:
	return {"ops": [["from_base_json", type, null, json_text]], "base": null, "result": parsed, "completed": true}

# JsonIO.CustomJson.fromBaseJson(Class<T>,T,String) -- stem json_io_custom_json_from_base_json.
static func source_json_io_custom_json_from_base_json_state(type: String, base: Variant, json_text: Variant, parsed: Variant) -> Dictionary:
	return {"ops": [["set_base_object", base], ["parse", "JsonReader", json_text], ["read_value", type, null]], "base_object": base, "result": parsed, "completed": true}
