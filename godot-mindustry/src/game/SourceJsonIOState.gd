extends RefCounted
class_name SourceJsonIOState

# JsonIO family (N2861, research C8-42 SLOT-A1 -- first JsonIO slice, Tier A).
# Frame F2 JsonIO-string (approved by Lasthope 2026-12-21): GD recreates the
# delegate semantics and JSON text handling (io.anuke. stripping, null throws,
# classTag dual registration, CustomJson base-object order); arc Json callee
# results (toJson/fromJson/readValue/prettyPrint bytes) arrive as descriptors.
# JsonIO.copy(T) is twin-register (original owner N2505). Java order below.

# JsonIO anon Json overrides B1 (N2868, C8-42 SLOT-B1, frame F2):
# MappableContent name legs, super delegates, resolveClass allowlist throw.

# JsonIO.writeValue(Object,Class,Class) -- stem json_io_write_value.
static func source_json_io_write_value_state(value_is_mappable: bool, value_name: Variant, value: Variant, known_type: Variant, element_type: Variant, writer_throws: bool) -> Dictionary:
	if value_is_mappable:
		if writer_throws:
			return {"ops": [["get_writer"], ["writer_value", value_name]], "written": null, "error": "RuntimeException", "completed": false, "super_called": false}
		return {"ops": [["get_writer"], ["writer_value", value_name]], "written": value_name, "error": "", "completed": true, "super_called": false}
	return {"ops": [["super_write_value", value, known_type, element_type]], "written": null, "error": "", "completed": true, "super_called": true}

# JsonIO.convertToString(Object) -- stem json_io_convert_to_string.
static func source_json_io_convert_to_string_state(object_is_mappable: bool, object_name: Variant, object: Variant, super_result: Variant) -> Dictionary:
	if object_is_mappable:
		return {"ops": [], "result": object_name, "super_called": false, "completed": true}
	return {"ops": [["super_convert_to_string", object]], "result": super_result, "super_called": true, "completed": true}

# JsonIO.resolveClass(String) -- stem json_io_resolve_class.
static func source_json_io_resolve_class_state(name: Variant, super_result: Variant, serializable: bool, json_serializable: bool) -> Dictionary:
	var ops: Array = [["super_resolve_class", name]]
	if super_result == null:
		return {"ops": ops, "result": null, "error": "NullPointerException", "message": "", "completed": false, "json_serializable_evaluated": false}
	if serializable:
		return {"ops": ops, "result": super_result, "error": "", "message": "", "completed": true, "json_serializable_evaluated": false}
	if json_serializable:
		return {"ops": ops, "result": super_result, "error": "", "message": "", "completed": true, "json_serializable_evaluated": true}
	return {"ops": ops, "result": null, "error": "SerializationException", "message": "Class deserialization not allowed: " + str(super_result), "completed": false, "json_serializable_evaluated": true}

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

# JsonIO.apply(Json) -- stem json_io_apply.
# Frame only (N2874, C8-42 SLOT-C1): element types, serializer registration
# order and filter class-tag loop; serializer bodies live in their own slices.
static func source_json_io_apply_state(json_present: bool, filter_simple_names: Array) -> Dictionary:
	if not json_present:
		return {"ops": [], "element_types": [], "serializers": [], "class_tags": [], "error": "NullPointerException", "completed": false}
	var element_types: Array = [["Rules", "spawns", "SpawnGroup"], ["Rules", "loadout", "ItemStack"]]
	var serializers: Array = ["MusicContainer", "Color", "Sector", "SectorPreset", "Liquid", "Attribute", "Item", "Team", "Block", "Planet", "Weather", "UnitType", "ItemStack", "UnlockableContent", "MapObjectives"]
	var ops: Array = []
	for element_type in element_types:
		ops.append(["set_element_type", element_type[0], element_type[1], element_type[2]])
	for serializer in serializers:
		ops.append(["set_serializer", serializer])
	var class_tags: Array = []
	for simple_name in filter_simple_names:
		ops.append(["filter_get", simple_name])
		var stripped: String = str(simple_name).replace("Filter", "")
		var tag: String = ""
		for i in stripped.length():
			if i == 0:
				tag += stripped[i].to_lower()
			elif stripped[i] != " ":
				tag += stripped[i]
		class_tags.append([tag, simple_name])
		ops.append(["add_class_tag", tag, simple_name])
	return {"ops": ops, "element_types": element_types, "serializers": serializers, "class_tags": class_tags, "error": "", "completed": true}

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

# JsonIO.read(Json,JsonValue,Class) [json_io_serializer_color_read] -- stem json_io_serializer_color_read.
static func source_json_io_serializer_color_read_state(is_string: bool, as_string: Variant, value_of_result: Variant, fields_result: Variant, type: Variant) -> Dictionary:
	if is_string:
		return {"ops": [["color_value_of", as_string]], "result": value_of_result, "as_string_evaluated": true, "completed": true}
	return {"ops": [["new_color"], ["read_fields"]], "result": fields_result, "as_string_evaluated": false, "completed": true}

# JsonIO.write(Json,Sector,Class) [json_io_serializer_sector_write] -- stem json_io_serializer_sector_write.
static func source_json_io_serializer_sector_write_state(object_present: bool, planet_present: bool, planet_name: Variant, sector_id: int, known_type: Variant) -> Dictionary:
	if not object_present or not planet_present:
		return {"ops": [], "written": null, "error": "NullPointerException", "completed": false}
	var written: String = str(planet_name) + "-" + str(sector_id)
	return {"ops": [["write_value", written]], "written": written, "error": "", "completed": true}

# JsonIO.read(Json,JsonValue,Class) [json_io_serializer_sector_read] -- stem json_io_serializer_sector_read.
static func source_json_io_serializer_sector_read_state(as_string: Variant, planet_result: Variant, sectors_size: int, sector_result: Variant, type: Variant) -> Dictionary:
	var ops: Array = [["as_string"]]
	if as_string == null:
		return {"ops": ops, "result": null, "planet_name": null, "sector_id": null, "error": "NullPointerException", "completed": false, "parse_evaluated": false}
	var name: String = str(as_string)
	var idx: int = name.rfind("-")
	ops.append(["last_index_of", "-"])
	if idx < 0:
		return {"ops": ops, "result": null, "planet_name": null, "sector_id": null, "error": "StringIndexOutOfBoundsException", "completed": false, "parse_evaluated": false}
	var planet_name: String = name.substr(0, idx)
	var id_text: String = name.substr(idx + 1)
	ops.append(["substring_planet", planet_name])
	ops.append(["get_by_name", "planet", planet_name])
	if planet_result == null:
		return {"ops": ops, "result": null, "planet_name": planet_name, "sector_id": null, "error": "NullPointerException", "completed": false, "parse_evaluated": false}
	ops.append(["parse_int", id_text])
	var digits: String = id_text
	var negative: bool = false
	if digits.begins_with("+") or digits.begins_with("-"):
		negative = digits.begins_with("-")
		digits = digits.substr(1)
	var valid: bool = not digits.is_empty()
	for i in digits.length():
		if digits[i] < "0" or digits[i] > "9":
			valid = false
	var sector_id: int = 0
	if valid:
		var magnitude: int = digits.to_int()
		if magnitude > 2147483648 or (magnitude == 2147483648 and not negative):
			valid = false
		else:
			sector_id = -magnitude if negative else magnitude
	if not valid:
		return {"ops": ops, "result": null, "planet_name": planet_name, "sector_id": null, "error": "NumberFormatException", "completed": false, "parse_evaluated": true}
	ops.append(["sectors_get", sector_id])
	if sector_id < 0 or sector_id >= sectors_size:
		return {"ops": ops, "result": null, "planet_name": planet_name, "sector_id": sector_id, "error": "IndexOutOfBoundsException", "completed": false, "parse_evaluated": true}
	return {"ops": ops, "result": sector_result, "planet_name": planet_name, "sector_id": sector_id, "error": "", "completed": true, "parse_evaluated": true}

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

# JsonIO.read(Json,JsonValue,Class) [json_io_serializer_liquid_read] -- stem json_io_serializer_liquid_read.
static func source_json_io_serializer_liquid_read_state(as_string: Variant, lookup_result: Variant, water_result: Variant, type: Variant) -> Dictionary:
	if as_string == null:
		return {"ops": [["as_string"]], "result": water_result, "completed": true, "lookup_evaluated": false, "as_string_calls": 1}
	var result: Variant = water_result if lookup_result == null else lookup_result
	return {"ops": [["as_string"], ["as_string"], ["get_by_name", "liquid", as_string]], "result": result, "completed": true, "lookup_evaluated": true, "as_string_calls": 2}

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

# JsonIO.read(Json,JsonValue,Class) [json_io_serializer_item_read] -- stem json_io_serializer_item_read.
static func source_json_io_serializer_item_read_state(as_string: Variant, lookup_result: Variant, copper_result: Variant, type: Variant) -> Dictionary:
	if as_string == null:
		return {"ops": [["as_string"]], "result": copper_result, "completed": true, "lookup_evaluated": false, "as_string_calls": 1}
	var result: Variant = copper_result if lookup_result == null else lookup_result
	return {"ops": [["as_string"], ["as_string"], ["get_by_name", "item", as_string]], "result": result, "completed": true, "lookup_evaluated": true, "as_string_calls": 2}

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

# JsonIO.read(Json,JsonValue,Class) [json_io_serializer_block_read] -- stem json_io_serializer_block_read.
static func source_json_io_serializer_block_read_state(as_string: Variant, lookup_result: Variant, fallback_result: Variant, fallback_lookup_result: Variant, air_result: Variant, type: Variant) -> Dictionary:
	var ops: Array = [["as_string"], ["get_by_name", "block", as_string]]
	if lookup_result != null:
		return {"ops": ops, "result": lookup_result, "completed": true, "fallback_evaluated": false, "as_string_calls": 1}
	ops.append(["as_string"])
	ops.append(["fallback_get", as_string, ""])
	ops.append(["get_by_name", "block", fallback_result])
	var result: Variant = air_result if fallback_lookup_result == null else fallback_lookup_result
	return {"ops": ops, "result": result, "completed": true, "fallback_evaluated": true, "as_string_calls": 2}

# JsonIO.write(Json,Planet,Class) [json_io_serializer_planet_write] -- stem json_io_serializer_planet_write.
static func source_json_io_serializer_planet_write_state(object_present: bool, object_name: Variant, known_type: Variant) -> Dictionary:
	if not object_present:
		return {"ops": [], "written": null, "error": "NullPointerException", "completed": false}
	return {"ops": [["write_value", object_name]], "written": object_name, "error": "", "completed": true}

# JsonIO.read(Json,JsonValue,Class) [json_io_serializer_planet_read] -- stem json_io_serializer_planet_read.
static func source_json_io_serializer_planet_read_state(as_string: Variant, lookup_result: Variant, serpulo_result: Variant, type: Variant) -> Dictionary:
	if as_string == null:
		return {"ops": [["as_string"]], "result": null, "completed": true, "lookup_evaluated": false, "as_string_calls": 1}
	var result: Variant = serpulo_result if lookup_result == null else lookup_result
	return {"ops": [["as_string"], ["as_string"], ["get_by_name", "planet", as_string]], "result": result, "completed": true, "lookup_evaluated": true, "as_string_calls": 2}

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

# JsonIO.read(Json,JsonValue,Class) [json_io_serializer_unit_type_read] -- stem json_io_serializer_unit_type_read.
static func source_json_io_serializer_unit_type_read_state(as_string: Variant, lookup_result: Variant, dagger_result: Variant, type: Variant) -> Dictionary:
	if as_string == null:
		return {"ops": [["as_string"]], "result": dagger_result, "completed": true, "lookup_evaluated": false, "as_string_calls": 1}
	var result: Variant = dagger_result if lookup_result == null else lookup_result
	return {"ops": [["as_string"], ["as_string"], ["get_by_name", "unit", as_string]], "result": result, "completed": true, "lookup_evaluated": true, "as_string_calls": 2}

# JsonIO.write(Json,ItemStack,Class) [json_io_serializer_item_stack_write] -- stem json_io_serializer_item_stack_write.
static func source_json_io_serializer_item_stack_write_state(object_present: bool, item: Variant, amount: int, known_type: Variant) -> Dictionary:
	if not object_present:
		return {"ops": [["write_object_start"]], "written": null, "error": "NullPointerException", "completed": false}
	return {"ops": [["write_object_start"], ["write_value", "item", item], ["write_value", "amount", amount], ["write_object_end"]], "written": {"item": item, "amount": amount}, "error": "", "completed": true}

# JsonIO.read(Json,JsonValue,Class) [json_io_serializer_item_stack_read] -- stem json_io_serializer_item_stack_read.
static func source_json_io_serializer_item_stack_read_state(item_result: Variant, amount: int, type: Variant) -> Dictionary:
	return {"ops": [["get_serializer", "Item"], ["serializer_read", "item"], ["get_int", "amount"], ["new_item_stack", item_result, amount]], "result": {"type": "ItemStack", "item": item_result, "amount": amount}, "completed": true}

# JsonIO.write(Json,UnlockableContent,Class) [json_io_serializer_unlockable_content_write] -- stem json_io_serializer_unlockable_content_write.
static func source_json_io_serializer_unlockable_content_write_state(object_present: bool, object_name: Variant, known_type: Variant) -> Dictionary:
	var written: Variant = object_name if object_present else null
	return {"ops": [["write_value", written]], "written": written, "error": "", "completed": true}

# JsonIO.read(Json,JsonValue,Class) [json_io_serializer_unlockable_content_read] -- stem json_io_serializer_unlockable_content_read.
static func source_json_io_serializer_unlockable_content_read_state(is_null: bool, as_string: Variant, by_name_result: Variant, by_name_is_unlockable: bool, type: Variant) -> Dictionary:
	if is_null:
		return {"ops": [], "result": null, "completed": true, "as_string_evaluated": false, "by_name_evaluated": false}
	var result: Variant = by_name_result if by_name_is_unlockable else null
	return {"ops": [["as_string"], ["by_name", as_string]], "result": result, "completed": true, "as_string_evaluated": true, "by_name_evaluated": true}

# JsonIO MapObjectives serializer pair (N2875, C8-42 SLOT-C2, frame F2):
# array frame, anonymous superclass leg, parents indexOf, editorPos pack;
# read two iterations, lowercase class-tag early return discarding added
# objectives, editorPos short unpack, parent bounds filter.

# JsonIO.write(Json,MapObjectives,Class) [json_io_serializer_map_objectives_write] -- stem json_io_serializer_map_objectives_write.
static func source_json_io_serializer_map_objectives_write_state(exec_present: bool, objectives: Array, known_type: Variant) -> Dictionary:
	var ops: Array = [["write_array_start"]]
	if not exec_present:
		return {"ops": ops, "written": null, "error": "NullPointerException", "completed": false}
	var ids: Array = []
	for objective in objectives:
		ids.append(objective.get("id"))
	var written: Array = []
	for objective in objectives:
		if not objective.get("present", true):
			return {"ops": ops, "written": written, "error": "NullPointerException", "completed": false}
		var used_class: Variant = objective.get("superclass_label") if objective.get("anonymous", false) else objective.get("class_label")
		ops.append(["write_object_start", used_class, null])
		ops.append(["write_fields", objective.get("fields")])
		ops.append(["write_array_start", "parents"])
		var parent_indices: Array = []
		for parent_id in objective.get("parent_ids", []):
			var index: int = ids.find(parent_id)
			parent_indices.append(index)
			ops.append(["write_value", index])
		ops.append(["write_array_end"])
		var editor_x: int = wrapi(int(objective.get("editor_x", 0)), -32768, 32768)
		var editor_y: int = wrapi(int(objective.get("editor_y", 0)), -32768, 32768)
		var editor_pos: int = (editor_x << 16) | (editor_y & 0xFFFF)
		ops.append(["write_value", "editorPos", editor_pos])
		ops.append(["write_object_end"])
		written.append({"class_label": used_class, "fields": objective.get("fields"), "parents": parent_indices, "editor_pos": editor_pos})
	ops.append(["write_array_end"])
	return {"ops": ops, "written": written, "error": "", "completed": true}

# JsonIO.read(Json,JsonValue,Class) [json_io_serializer_map_objectives_read] -- stem json_io_serializer_map_objectives_read.
static func source_json_io_serializer_map_objectives_read_state(data_present: bool, values: Array, type: Variant) -> Dictionary:
	var ops: Array = [["new_map_objectives"]]
	if not data_present:
		return {"ops": ops, "result": null, "error": "NullPointerException", "completed": false, "early_return": false}
	var objectives: Array = []
	for value in values:
		if value.get("has_class", false):
			var class_string: Variant = value.get("class_string")
			if class_string == null:
				return {"ops": ops, "result": null, "error": "NullPointerException", "completed": false, "early_return": false}
			if str(class_string).is_empty():
				return {"ops": ops, "result": null, "error": "StringIndexOutOfBoundsException", "completed": false, "early_return": false}
			if str(class_string)[0] >= "a" and str(class_string)[0] <= "z":
				ops.append(["new_map_objectives"])
				return {"ops": ops, "result": {"type": "MapObjectives", "objectives": []}, "error": "", "completed": true, "early_return": true}
		ops.append(["read_value", "MapObjective"])
		var objective: Variant = value.get("read_result")
		var editor_x: Variant = null
		var editor_y: Variant = null
		if value.get("has_editor_pos", false):
			ops.append(["get_int", "editorPos"])
			if objective == null:
				return {"ops": ops, "result": null, "error": "NullPointerException", "completed": false, "early_return": false}
			var pos: int = int(value.get("editor_pos", 0))
			editor_x = wrapi(pos >> 16, -32768, 32768)
			editor_y = wrapi(pos, -32768, 32768)
		ops.append(["all_add", objective])
		if objective == null:
			return {"ops": ops, "result": null, "error": "NullPointerException", "completed": false, "early_return": false}
		ops.append(["validate", objective])
		objectives.append({"objective": objective, "editor_x": editor_x, "editor_y": editor_y, "parents": []})
	for i in values.size():
		var value: Dictionary = values[i]
		if not value.get("parents_present", true):
			return {"ops": ops, "result": null, "error": "NullPointerException", "completed": false, "early_return": false}
		for parent_value in value.get("parents", []):
			var val: int = int(parent_value)
			if val >= 0 and val < objectives.size():
				objectives[i]["parents"].append(val)
				ops.append(["parents_add", i, val])
	return {"ops": ops, "result": {"type": "MapObjectives", "objectives": objectives}, "error": "", "completed": true, "early_return": false}

# JsonIO.CustomJson.fromJson(Class<T>,String) -- stem json_io_custom_json_from_json.
static func source_json_io_custom_json_from_json_state(type: String, json_text: Variant, parsed: Variant) -> Dictionary:
	return {"ops": [["from_base_json", type, null, json_text]], "base": null, "result": parsed, "completed": true}

# JsonIO.CustomJson.fromBaseJson(Class<T>,T,String) -- stem json_io_custom_json_from_base_json.
static func source_json_io_custom_json_from_base_json_state(type: String, base: Variant, json_text: Variant, parsed: Variant) -> Dictionary:
	return {"ops": [["set_base_object", base], ["parse", "JsonReader", json_text], ["read_value", type, null]], "base_object": base, "result": parsed, "completed": true}

# JsonIO.CustomJson.newInstance(Class) -- stem json_io_custom_json_new_instance.
static func source_json_io_custom_json_new_instance_state(base_present: bool, base_class: Variant, type: Variant, base_object: Variant, super_result: Variant) -> Dictionary:
	if not base_present:
		return {"ops": [["super_new_instance", type]], "result": super_result, "base_class_evaluated": false, "completed": true}
	if base_class != type:
		return {"ops": [["super_new_instance", type]], "result": super_result, "base_class_evaluated": true, "completed": true}
	return {"ops": [], "result": base_object, "base_class_evaluated": true, "completed": true}
