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

# JsonIO serializer anon family A2 (N2862, C8-42 SLOT-A2, frame F2):
# writeValue(name/toString/planet-id) and read lookups; null object NPE legs,
# MusicContainer isString short-circuit. Java order, before CustomJson.

# JsonIO.write(Json,MusicContainer,Class) [json_io_serializer_music_container_write] -- stem json_io_serializer_music_container_write.
static func source_json_io_serializer_music_container_write_state(object_present: bool, object_name: Variant, known_type: Variant) -> Dictionary:
	if not object_present:
		return {"ops": [], "written": null, "error": "NullPointerException", "completed": false}
	return {"ops": [["write_value", object_name]], "written": object_name, "error": "", "completed": true}

# JsonIO.read(Json,JsonValue,Class) [json_io_serializer_music_container_read] -- stem json_io_serializer_music_container_read.
static func source_json_io_serializer_music_container_read_state(is_string: bool, as_string: Variant, type: Variant) -> Dictionary:
	var resolved_name: Variant = as_string if is_string else ""
	return {"ops": [["new_music_container", resolved_name]], "result": {"type": "MusicContainer", "name": resolved_name}, "as_string_evaluated": is_string, "completed": true}

# JsonIO.write(Json,Color,Class) [json_io_serializer_color_write] -- stem json_io_serializer_color_write.
static func source_json_io_serializer_color_write_state(object_present: bool, object_to_string: Variant, known_type: Variant) -> Dictionary:
	if not object_present:
		return {"ops": [], "written": null, "error": "NullPointerException", "completed": false}
	return {"ops": [["write_value", object_to_string]], "written": object_to_string, "error": "", "completed": true}

# JsonIO.write(Json,Sector,Class) [json_io_serializer_sector_write] -- stem json_io_serializer_sector_write.
static func source_json_io_serializer_sector_write_state(object_present: bool, planet_present: bool, planet_name: Variant, sector_id: int, known_type: Variant) -> Dictionary:
	if not object_present or not planet_present:
		return {"ops": [], "written": null, "error": "NullPointerException", "completed": false}
	var written: String = str(planet_name) + "-" + str(sector_id)
	return {"ops": [["write_value", written]], "written": written, "error": "", "completed": true}

# JsonIO.write(Json,SectorPreset,Class) [json_io_serializer_sector_preset_write] -- stem json_io_serializer_sector_preset_write.
static func source_json_io_serializer_sector_preset_write_state(object_present: bool, object_name: Variant, known_type: Variant) -> Dictionary:
	if not object_present:
		return {"ops": [], "written": null, "error": "NullPointerException", "completed": false}
	return {"ops": [["write_value", object_name]], "written": object_name, "error": "", "completed": true}

# JsonIO.read(Json,JsonValue,Class) [json_io_serializer_sector_preset_read] -- stem json_io_serializer_sector_preset_read.
static func source_json_io_serializer_sector_preset_read_state(as_string: Variant, lookup_result: Variant, type: Variant) -> Dictionary:
	return {"ops": [["get_by_name", "sector", as_string]], "result": lookup_result, "completed": true}

# JsonIO.write(Json,Liquid,Class) [json_io_serializer_liquid_write] -- stem json_io_serializer_liquid_write.
static func source_json_io_serializer_liquid_write_state(object_present: bool, object_name: Variant, known_type: Variant) -> Dictionary:
	if not object_present:
		return {"ops": [], "written": null, "error": "NullPointerException", "completed": false}
	return {"ops": [["write_value", object_name]], "written": object_name, "error": "", "completed": true}

# JsonIO.write(Json,Attribute,Class) [json_io_serializer_attribute_write] -- stem json_io_serializer_attribute_write.
static func source_json_io_serializer_attribute_write_state(object_present: bool, object_name: Variant, known_type: Variant) -> Dictionary:
	if not object_present:
		return {"ops": [], "written": null, "error": "NullPointerException", "completed": false}
	return {"ops": [["write_value", object_name]], "written": object_name, "error": "", "completed": true}

# JsonIO.read(Json,JsonValue,Class) [json_io_serializer_attribute_read] -- stem json_io_serializer_attribute_read.
static func source_json_io_serializer_attribute_read_state(as_string: Variant, attribute_result: Variant, type: Variant) -> Dictionary:
	return {"ops": [["attribute_get", as_string]], "result": attribute_result, "completed": true}

# JsonIO.write(Json,Item,Class) [json_io_serializer_item_write] -- stem json_io_serializer_item_write.
static func source_json_io_serializer_item_write_state(object_present: bool, object_name: Variant, known_type: Variant) -> Dictionary:
	if not object_present:
		return {"ops": [], "written": null, "error": "NullPointerException", "completed": false}
	return {"ops": [["write_value", object_name]], "written": object_name, "error": "", "completed": true}

# JsonIO serializer anon family A3 (N2863, C8-42 SLOT-A3, frame F2):
# Team id write/read, name writes, Weather read, ItemStack read order,
# UnlockableContent null-ternary write. Java order, before CustomJson.

# JsonIO.write(Json,Team,Class) [json_io_serializer_team_write] -- stem json_io_serializer_team_write.
static func source_json_io_serializer_team_write_state(object_present: bool, object_id: Variant, known_type: Variant) -> Dictionary:
	if not object_present:
		return {"ops": [], "written": null, "error": "NullPointerException", "completed": false}
	return {"ops": [["write_value", object_id]], "written": object_id, "error": "", "completed": true}

# JsonIO.read(Json,JsonValue,Class) [json_io_serializer_team_read] -- stem json_io_serializer_team_read.
static func source_json_io_serializer_team_read_state(as_int: int, team_result: Variant, type: Variant) -> Dictionary:
	return {"ops": [["team_get", as_int]], "result": team_result, "completed": true}

# JsonIO.write(Json,Block,Class) [json_io_serializer_block_write] -- stem json_io_serializer_block_write.
static func source_json_io_serializer_block_write_state(object_present: bool, object_name: Variant, known_type: Variant) -> Dictionary:
	if not object_present:
		return {"ops": [], "written": null, "error": "NullPointerException", "completed": false}
	return {"ops": [["write_value", object_name]], "written": object_name, "error": "", "completed": true}

# JsonIO.write(Json,Planet,Class) [json_io_serializer_planet_write] -- stem json_io_serializer_planet_write.
static func source_json_io_serializer_planet_write_state(object_present: bool, object_name: Variant, known_type: Variant) -> Dictionary:
	if not object_present:
		return {"ops": [], "written": null, "error": "NullPointerException", "completed": false}
	return {"ops": [["write_value", object_name]], "written": object_name, "error": "", "completed": true}

# JsonIO.write(Json,Weather,Class) [json_io_serializer_weather_write] -- stem json_io_serializer_weather_write.
static func source_json_io_serializer_weather_write_state(object_present: bool, object_name: Variant, known_type: Variant) -> Dictionary:
	if not object_present:
		return {"ops": [], "written": null, "error": "NullPointerException", "completed": false}
	return {"ops": [["write_value", object_name]], "written": object_name, "error": "", "completed": true}

# JsonIO.read(Json,JsonValue,Class) [json_io_serializer_weather_read] -- stem json_io_serializer_weather_read.
static func source_json_io_serializer_weather_read_state(as_string: Variant, lookup_result: Variant, type: Variant) -> Dictionary:
	return {"ops": [["get_by_name", "weather", as_string]], "result": lookup_result, "completed": true}

# JsonIO.write(Json,UnitType,Class) [json_io_serializer_unit_type_write] -- stem json_io_serializer_unit_type_write.
static func source_json_io_serializer_unit_type_write_state(object_present: bool, object_name: Variant, known_type: Variant) -> Dictionary:
	if not object_present:
		return {"ops": [], "written": null, "error": "NullPointerException", "completed": false}
	return {"ops": [["write_value", object_name]], "written": object_name, "error": "", "completed": true}

# JsonIO.read(Json,JsonValue,Class) [json_io_serializer_item_stack_read] -- stem json_io_serializer_item_stack_read.
static func source_json_io_serializer_item_stack_read_state(item_result: Variant, amount: int, type: Variant) -> Dictionary:
	return {"ops": [["get_serializer", "Item"], ["serializer_read", "item"], ["get_int", "amount"], ["new_item_stack", item_result, amount]], "result": {"type": "ItemStack", "item": item_result, "amount": amount}, "completed": true}

# JsonIO.write(Json,UnlockableContent,Class) [json_io_serializer_unlockable_content_write] -- stem json_io_serializer_unlockable_content_write.
static func source_json_io_serializer_unlockable_content_write_state(object_present: bool, object_name: Variant, known_type: Variant) -> Dictionary:
	var written: Variant = object_name if object_present else null
	return {"ops": [["write_value", written]], "written": written, "error": "", "completed": true}

# JsonIO.CustomJson.fromJson(Class<T>,String) -- stem json_io_custom_json_from_json.
static func source_json_io_custom_json_from_json_state(type: String, json_text: Variant, parsed: Variant) -> Dictionary:
	return {"ops": [["from_base_json", type, null, json_text]], "base": null, "result": parsed, "completed": true}

# JsonIO.CustomJson.fromBaseJson(Class<T>,T,String) -- stem json_io_custom_json_from_base_json.
static func source_json_io_custom_json_from_base_json_state(type: String, base: Variant, json_text: Variant, parsed: Variant) -> Dictionary:
	return {"ops": [["set_base_object", base], ["parse", "JsonReader", json_text], ["read_value", type, null]], "base_object": base, "result": parsed, "completed": true}
