extends RefCounted
class_name SourceContentParserState


# ContentParser family (N2649, batch C8-34
# SLOT-C3 -- Tier C). One factory of
# mindustry.mod.ContentParser (ContentParser.java):
# parser (923).
# All inputs are precomputed frame values -- no live
# game object is read.


# ContentParser parser resolveClass(String)
# override (N2822, ContentParser.java:414-420):
# allowed resolution delegates to the Json
# superclass result descriptor; disallowed
# throws the exact SerializationException
# message built in GD, no super op. Frame:
# descriptor (JsonValue/class-map), confirmed
# by main thread at numbering.
static func source_content_parser_resolve_class_state(allow_class_resolution: bool, name: String, super_resolved: Variant) -> Dictionary:
	if allow_class_resolution:
		return {"resolved": super_resolved, "throws": false, "error_message": null, "ops": [["super_resolve_class", name]]}
	return {"resolved": null, "throws": true, "error_message": "Resolving arbitrary classes (" + name + ") is not allowed. Use short names for classes only (without the package prefix).", "ops": []}

# ContentParser parser newInstance(Class)
# override (N2822, ContentParser.java:423-427):
# superclass instance first, onNewInstance hook
# second with the same object by identity, the
# superclass object returns unchanged.
static func source_content_parser_new_instance_state(type_name: String, super_instance: Variant) -> Dictionary:
	return {"instance": super_instance, "ops": [["super_new_instance", type_name], ["on_new_instance", super_instance, type_name]]}

# ContentParser parser readValue(Class, Class,
# JsonValue, Class) override (N2822,
# ContentParser.java:430-439): internalRead
# result descriptor returns as-is; the null /
# wrapper / primitive guard short-circuits in
# Java order (flags pin what was evaluated),
# checkNullFields runs inside the guard and
# the listeners hook only for object json.
static func source_content_parser_read_value_state(type_name: Variant, element_type_name: Variant, key_type_name: Variant, t: Variant, t_is_wrapper: bool, type_is_primitive: bool, json_is_object: bool) -> Dictionary:
	var ops: Array = [["internal_read", type_name, element_type_name, key_type_name]]
	var wrapper_checked: bool = false
	var primitive_checked: bool = false
	var object_checked: bool = false
	var check_null_fields: bool = false
	var listeners_parsed: bool = false
	if t != null:
		wrapper_checked = true
		if not t_is_wrapper:
			var guard: bool = type_name == null
			if not guard:
				primitive_checked = true
				guard = not type_is_primitive
			if guard:
				check_null_fields = true
				ops.append(["check_null_fields", t])
				object_checked = true
				if json_is_object:
					listeners_parsed = true
					ops.append(["listeners_parsed", type_name, t])
	return {"result": t, "check_null_fields": check_null_fields, "listeners_parsed": listeners_parsed, "wrapper_checked": wrapper_checked, "primitive_checked": primitive_checked, "object_checked": object_checked, "ops": ops}

# Java String.split("/") mirror: trailing
# empty parts are dropped, interior and
# leading empties are kept.
static func _content_parser_split_slash(text: String) -> Array:
	var parts: Array = text.split("/")
	while parts.size() > 0 and parts[parts.size() - 1] == "":
		parts.remove_at(parts.size() - 1)
	return parts


# arc Strings.parseInt(String, int) mirror:
# Integer.parseInt or the default on failure.
static func _content_parser_parse_int_default(text: String, default_value: int) -> int:
	if text.is_empty():
		return default_value
	var start: int = 0
	if text[0] == "+" or text[0] == "-":
		start = 1
	if start >= text.length():
		return default_value
	for i in range(start, text.length()):
		var c: String = text[i]
		if c < "0" or c > "9":
			return default_value
	var value: int = text.to_int()
	if value < -2147483648 or value > 2147483647:
		return default_value
	return value


# ContentParser parser internalRead(Class,
# Class, JsonValue, Class) override (N2851,
# ContentParser.java:441-521): branch order
# is exact Java order -- class parser, Env
# bitfield, item/payload/liquid slash syntax,
# Rect array, UnlockableContent locate across
# typesToSearch, Content by-name lookup with
# mod prefix, then the Json superclass result
# descriptor. Callee results (class parser,
# Env fields, fromJson, content lookups,
# locate, super) arrive as descriptors; ops
# pin evaluation order and short-circuits.
static func source_content_parser_internal_read_state(type_name: Variant, element_type_name: Variant, key_type_name: Variant, json_is_array: bool, json_is_string: bool, json_string: String, json_name: Variant, json_size: int, json_children: Array, json_floats: Array, has_class_parser: bool, class_parser_result: Variant, class_parser_error: Variant, env_values: Dictionary, from_json_result: Variant, payload_unit: Variant, payload_block: Variant, locate_results: Dictionary, is_content_assignable: bool, content_type: Variant, type_simple_name: String, current_mod_name: Variant, content_by_name: Dictionary, super_result: Variant) -> Dictionary:
	var ops: Array = []
	var array_checked: bool = false
	var string_checked: bool = false
	var payload_block_checked: bool = false
	if type_name != null:
		ops.append(["class_parsers_contains", type_name])
		if has_class_parser:
			ops.append(["class_parser_parse", type_name])
			if class_parser_error != null:
				if class_parser_error.get("runtime", false):
					return {"result": null, "branch": "class_parser", "throws": true, "error_kind": "runtime", "error_message": class_parser_error.get("message"), "ops": ops, "payload_block_checked": payload_block_checked, "array_checked": array_checked, "string_checked": string_checked}
				return {"result": null, "branch": "class_parser", "throws": true, "error_kind": "runtime_wrapped", "error_message": class_parser_error.get("message"), "ops": ops, "payload_block_checked": payload_block_checked, "array_checked": array_checked, "string_checked": string_checked}
			return {"result": class_parser_result, "branch": "class_parser", "throws": false, "error_kind": null, "error_message": null, "ops": ops, "payload_block_checked": payload_block_checked, "array_checked": array_checked, "string_checked": string_checked}
		if type_name == "int" or type_name == "Integer":
			array_checked = true
			if json_is_array:
				var value: int = 0
				for child in json_children:
					if not child[0]:
						return {"result": null, "branch": "env_bits", "throws": true, "error_kind": "serialization", "error_message": "Integer bitfield values must all be strings. Found: " + str(child[2]), "ops": ops, "payload_block_checked": payload_block_checked, "array_checked": array_checked, "string_checked": string_checked}
					ops.append(["env_get", child[1]])
					value = value | int(env_values.get(child[1], 0))
				return {"result": value, "branch": "env_bits", "throws": false, "error_kind": null, "error_message": null, "ops": ops, "payload_block_checked": payload_block_checked, "array_checked": array_checked, "string_checked": string_checked}
		if type_name == "ItemStack":
			string_checked = true
			if json_is_string and json_string.contains("/"):
				var split: Array = _content_parser_split_slash(json_string)
				if split.size() < 2:
					return {"result": null, "branch": "item_stack", "throws": true, "error_kind": "index_out_of_bounds", "error_message": "1", "ops": ops, "payload_block_checked": payload_block_checked, "array_checked": array_checked, "string_checked": string_checked}
				ops.append(["from_json", "ItemStack", "{item: " + split[0] + ", amount: " + split[1] + "}"])
				return {"result": from_json_result, "branch": "item_stack", "throws": false, "error_kind": null, "error_message": null, "ops": ops, "payload_block_checked": payload_block_checked, "array_checked": array_checked, "string_checked": string_checked}
		if type_name == "PayloadStack":
			string_checked = true
			if json_is_string and json_string.contains("/"):
				var split: Array = _content_parser_split_slash(json_string)
				if split.size() < 2:
					return {"result": null, "branch": "payload_stack", "throws": true, "error_kind": "index_out_of_bounds", "error_message": "1", "ops": ops, "payload_block_checked": payload_block_checked, "array_checked": array_checked, "string_checked": string_checked}
				var number: int = _content_parser_parse_int_default(split[1], 1)
				ops.append(["content_unit", split[0]])
				var cont: Variant = payload_unit
				if cont == null:
					payload_block_checked = true
					ops.append(["content_block", split[0]])
					cont = payload_block
				if cont == null:
					cont = "router"
				return {"result": {"kind": "PayloadStack", "content": cont, "amount": number}, "branch": "payload_stack", "throws": false, "error_kind": null, "error_message": null, "ops": ops, "payload_block_checked": payload_block_checked, "array_checked": array_checked, "string_checked": string_checked}
		string_checked = true
		if json_is_string and json_string.contains("/"):
			var split: Array = _content_parser_split_slash(json_string)
			if type_name == "LiquidStack" or type_name == "ConsumeLiquid":
				if split.size() < 2:
					return {"result": null, "branch": "liquid_stack" if type_name == "LiquidStack" else "consume_liquid", "throws": true, "error_kind": "index_out_of_bounds", "error_message": "1", "ops": ops, "payload_block_checked": payload_block_checked, "array_checked": array_checked, "string_checked": string_checked}
				ops.append(["from_json", type_name, "{liquid: " + split[0] + ", amount: " + split[1] + "}"])
				return {"result": from_json_result, "branch": "liquid_stack" if type_name == "LiquidStack" else "consume_liquid", "throws": false, "error_kind": null, "error_message": null, "ops": ops, "payload_block_checked": payload_block_checked, "array_checked": array_checked, "string_checked": string_checked}
		if type_name == "Rect":
			array_checked = true
			if json_is_array and json_size == 4:
				return {"result": {"kind": "Rect", "x": json_floats[0], "y": json_floats[1], "width": json_floats[2], "height": json_floats[3]}, "branch": "rect", "throws": false, "error_kind": null, "error_message": null, "ops": ops, "payload_block_checked": payload_block_checked, "array_checked": array_checked, "string_checked": string_checked}
		if type_name == "UnlockableContent":
			for ctype in ["block", "item", "unit", "liquid", "planet"]:
				ops.append(["locate", ctype, json_string])
				var found: Variant = locate_results.get(ctype)
				if found != null:
					return {"result": found, "branch": "unlockable_content", "throws": false, "error_kind": null, "error_message": null, "ops": ops, "payload_block_checked": payload_block_checked, "array_checked": array_checked, "string_checked": string_checked}
			var name_text: String = "null" if json_name == null else str(json_name)
			return {"result": null, "branch": "unlockable_content", "throws": true, "error_kind": "illegal_argument", "error_message": "\"" + name_text + "\": No content found with name '" + json_string + "'.", "ops": ops, "payload_block_checked": payload_block_checked, "array_checked": array_checked, "string_checked": string_checked}
		if is_content_assignable:
			if content_type == null:
				return {"result": null, "branch": "content", "throws": true, "error_kind": "illegal_argument", "error_message": "No content type for class: " + type_simple_name, "ops": ops, "payload_block_checked": payload_block_checked, "array_checked": array_checked, "string_checked": string_checked}
			var prefix: String = "" if current_mod_name == null else str(current_mod_name) + "-"
			ops.append(["get_by_name", content_type, prefix + json_string])
			var one: Variant = content_by_name.get(prefix + json_string)
			if one != null:
				return {"result": one, "branch": "content", "throws": false, "error_kind": null, "error_message": null, "ops": ops, "payload_block_checked": payload_block_checked, "array_checked": array_checked, "string_checked": string_checked}
			ops.append(["get_by_name", content_type, json_string])
			var two: Variant = content_by_name.get(json_string)
			if two != null:
				return {"result": two, "branch": "content", "throws": false, "error_kind": null, "error_message": null, "ops": ops, "payload_block_checked": payload_block_checked, "array_checked": array_checked, "string_checked": string_checked}
			var name_prefix: String = "" if json_name == null else "\"" + str(json_name) + "\": "
			return {"result": null, "branch": "content", "throws": true, "error_kind": "illegal_argument", "error_message": name_prefix + "No " + str(content_type) + " found with name '" + json_string + "'.\nMake sure '" + json_string + "' is spelled correctly, and that it really exists!\nThis may also occur because its file failed to parse.", "ops": ops, "payload_block_checked": payload_block_checked, "array_checked": array_checked, "string_checked": string_checked}
	ops.append(["super_read_value", type_name, element_type_name, key_type_name])
	return {"result": super_result, "branch": "super", "throws": false, "error_kind": null, "error_message": null, "ops": ops, "payload_block_checked": payload_block_checked, "array_checked": array_checked, "string_checked": string_checked}


# arc Strings.capitalize mirror for the
# readBlockConsumers remove case: underscore
# and hyphen become spaces, the following
# character uppercases.
static func _content_parser_capitalize(text: String) -> String:
	var result: String = ""
	for i in text.length():
		var c: String = text[i]
		if c == "_" or c == "-":
			result += " "
		elif i == 0 or text[i - 1] == "_" or text[i - 1] == "-":
			result += c.to_upper()
		else:
			result += c
	return result

# ContentParser.readBlockConsumers(Block,
# JsonValue) (N2822, ContentParser.java:
# 524-576): children switch in order, each
# case an op descriptor; remove resolves the
# capitalized Consume class name and warns
# verbatim on the plain Consume fallback;
# items/liquids branch array/string/other,
# boost variants chain the boost marker;
# unknown child throws the exact message
# with prior ops kept and the consumes key
# NOT removed; success removes it last.
# Frame: child descriptors precomputed
# (is_string/is_array/is_number, as_string,
# as_string_array, as_float, find_result,
# read_value_result, resolve_results).
static func source_content_parser_read_block_consumers_state(block_name: String, children: Array) -> Dictionary:
	var ops: Array = []
	for child in children:
		var child_name: String = child.get("name", "")
		match child_name:
			"remove":
				var values: Array = [child.get("as_string")] if child.get("is_string", false) else child.get("as_string_array", [])
				for type in values:
					if type == "all":
						ops.append(["remove_consumers_all"])
					else:
						var consume_name: String = "Consume" + _content_parser_capitalize(type)
						ops.append(["resolve", consume_name, "Consume"])
						var resolved: Variant = child.get("resolve_results", {}).get(type)
						if resolved != "Consume":
							ops.append(["remove_consumers_assignable", resolved])
						else:
							ops.append(["warn", "Unknown consumer type '@' (Class: @) in consume: remove.", type, consume_name])
			"item":
				ops.append(["consume_item", child.get("find_result")])
			"itemCharged":
				ops.append(["consume", "ConsumeItemCharged", child.get("read_value_result")])
			"itemFlammable":
				ops.append(["consume", "ConsumeItemFlammable", child.get("read_value_result")])
			"itemRadioactive":
				ops.append(["consume", "ConsumeItemRadioactive", child.get("read_value_result")])
			"itemExplosive":
				ops.append(["consume", "ConsumeItemExplosive", child.get("read_value_result")])
			"itemList":
				ops.append(["consume", "ConsumeItemList", child.get("read_value_result")])
			"itemExplode":
				ops.append(["consume", "ConsumeItemExplode", child.get("read_value_result")])
			"items":
				if child.get("is_array", false):
					ops.append(["consume_items_array", child.get("read_value_result")])
				elif child.get("is_string", false):
					ops.append(["consume_items_single", child.get("read_value_result")])
				else:
					ops.append(["consume", "ConsumeItems", child.get("read_value_result")])
			"itemsBoost":
				if child.get("is_array", false):
					ops.append(["consume_items_array", child.get("read_value_result"), "boost"])
				else:
					ops.append(["consume", "ConsumeItems", child.get("read_value_result"), "boost"])
			"liquidFlammable":
				ops.append(["consume", "ConsumeLiquidFlammable", child.get("read_value_result")])
			"liquid":
				ops.append(["consume", "ConsumeLiquid", child.get("read_value_result")])
			"liquids":
				if child.get("is_array", false):
					ops.append(["consume_liquids_array", child.get("read_value_result")])
				else:
					ops.append(["consume", "ConsumeLiquids", child.get("read_value_result")])
			"coolant":
				ops.append(["consume", "ConsumeCoolant", child.get("read_value_result")])
			"liquidsBoost":
				if child.get("is_array", false):
					ops.append(["consume_liquids_array", child.get("read_value_result"), "boost"])
				else:
					ops.append(["consume", "ConsumeLiquids", child.get("read_value_result"), "boost"])
			"power":
				if child.get("is_number", false):
					ops.append(["consume_power", child.get("as_float")])
				else:
					ops.append(["consume", "ConsumePower", child.get("read_value_result")])
			"powerBuffered":
				ops.append(["consume_power_buffered", child.get("as_float")])
			_:
				return {"ops": ops, "removed_consumes": false, "throws": true, "error_message": "Unknown consumption type: '" + child_name + "' for block '" + block_name + "'."}
	return {"ops": ops, "removed_consumes": true, "throws": false, "error_message": null}

# ContentParser.unitType(JsonValue) (N2788,
# ContentParser.java:887-902): null value and
# the flying case both give the UnitEntity
# provider; ten string cases map to provider
# class names; anything else throws the exact
# Java message (which omits tank/hover) built
# in GD. Frame: value.asString() precomputed,
# provider descriptor by class name.
static func source_content_parser_unit_type_state(value: Variant) -> Dictionary:
	if value == null:
		return {"provider": "UnitEntity", "throws": false, "error_message": null}
	var provider: Variant = {"flying": "UnitEntity", "mech": "MechUnit", "legs": "LegsUnit", "naval": "UnitWaterMove", "payload": "PayloadUnit", "missile": "TimedKillUnit", "tank": "TankUnit", "hover": "ElevationMoveUnit", "tether": "BuildingTetherPayloadUnit", "crawl": "CrawlUnit"}.get(value)
	if provider == null:
		return {"provider": null, "throws": true, "error_message": "Invalid unit type: '" + value + "'. Must be 'flying/mech/legs/naval/payload/missile/tether/crawl'."}
	return {"provider": provider, "throws": false, "error_message": null}

# ContentParser.getString(JsonValue, String) (N2708,
# ContentParser.java:904-910):
#     private String getString(JsonValue value, String key){
#         if(value.has(key)){
#             return value.getString(key);
#         }else{
#             throw new IllegalArgumentException(...);
#         }
#     }
# Frame: arc JsonValue dict frame -- child key maps
# to its string value (null child stays null, error
# null); a missing key returns the exact Java
# IllegalArgumentException message as a throw
# descriptor. Not the F2 JsonIO-string frame.
static func source_content_parser_get_string_state(value: Dictionary, key: String) -> Dictionary:
	if value.has(key):
		return {"value": value.get(key), "error": null}
	return {"value": null, "error": "You are missing a \"" + key + "\". It must be added before the file can be parsed."}

# ContentParser.getType(JsonValue) (N2708,
# ContentParser.java:912-914):
#     private String getType(JsonValue value){
#         return getString(value, "type");
#     }
# Frame: pure delegate to the sibling get_string
# function with the literal key.
static func source_content_parser_get_type_state(value: Dictionary) -> Dictionary:
	return source_content_parser_get_string_state(value, "type")

# ContentParser.find(ContentType, String) (N2745,
# ContentParser.java:916-921): vanilla name first,
# mod-name fallback only on miss with a mod, exact
# Java throw message built in GD on double miss.
# Frame: lookup descriptor keyed by queried name.
static func source_content_parser_find_state(type_name: String, name: String, current_mod_name: Variant, lookup: Dictionary) -> Dictionary:
	var queried: Array = [name]
	var content: Variant = lookup.get(name)
	if content == null and current_mod_name != null:
		queried.append(current_mod_name + "-" + name)
		content = lookup.get(current_mod_name + "-" + name)
	if content == null:
		return {"content": null, "error": "No " + type_name + " found with name '" + name + "'", "queried_names": queried}
	return {"content": content, "error": null, "queried_names": queried}

# ContentParser.parser(ContentType, Func) (ContentParser.java:923-935):
#     private <T extends Content> TypeParser<T> parser(ContentType type, Func<String, T> constructor){
#         return (mod, name, value) -> {
#             T item;
#             if(allowPatching && locate(type, name) != null){
#                 item = (T)locate(type, name);
#                 readBundle(type, name, value);
#             }else{
#                 readBundle(type, name, value);
#                 item = constructor.get(mod + "-" + name);
#             }
#             currentContent = item;
#             read(() -> readFields(item, value));
#             return item;
#         };
#     }
# Frame (main-thread decision, factory frame): GD ports the
# factory act of CREATING a parser -- the returned dict
# binds the ContentType name and the constructor name.
# The lambda body (locate/readBundle/construct/readFields)
# is an anonymous method with no own jm; it belongs to
# the ContentParser C pool for later batches and is NOT
# ported here. The constructor arrives as its precomputed
# name (e.g. "Item"); GD never calls it.
static func source_content_parser_parser_state(type_name: String, constructor_name: String) -> Dictionary:
	return {"parser": {"content_type": type_name, "constructor": constructor_name}}

# ContentParser.readBundle(ContentType, String,
# JsonValue) (N2788, ContentParser.java:939-961):
# entry name from the located unlockable content
# only when patching, else mod-name; name and
# description put into the root bundle properties
# only when the bundle lacks the key (localized
# fields set only on that put), value keys always
# removed. Frame: locate/bundle-has results and
# bundle parent depth precomputed; input value
# never mutated.
static func source_content_parser_read_bundle_state(type_name: String, name: String, value: Dictionary, allow_patching: bool, located: Variant, current_mod_name: String, bundle_has: Dictionary, bundle_depth: int) -> Dictionary:
	var cont: Variant = located if allow_patching and located != null and located.get("is_unlockable", false) else null
	var entry_name: String = type_name + "." + current_mod_name + "-" + name + "." if cont == null else type_name + "." + cont.get("name") + "."
	var properties: Dictionary = {}
	var localized_name: Variant = null
	var description: Variant = null
	var remaining: Dictionary = value.duplicate()
	if remaining.has("name"):
		if not bundle_has.get("name", false):
			properties[entry_name + "name"] = remaining.get("name")
			if cont != null:
				localized_name = remaining.get("name")
		remaining.erase("name")
	if remaining.has("description"):
		if not bundle_has.get("description", false):
			properties[entry_name + "description"] = remaining.get("description")
			if cont != null:
				description = remaining.get("description")
		remaining.erase("description")
	return {"entry_name": entry_name, "properties": properties, "localized_name": localized_name, "description": description, "value": remaining, "bundle_hops": bundle_depth}

# ContentParser.read(Runnable) (N2788,
# ContentParser.java:964-980): capture the
# current content/mod/file context into the
# queued lambda descriptor; after the run, a
# non-null content is removed from toBeParsed
# and null-checked. Frame: context tokens by
# identity, run by name.
static func source_content_parser_read_state(current_content: Variant, current_mod: Variant, current_file: Variant, run_name: String) -> Dictionary:
	var post_ops: Array = [["to_be_parsed_remove"], ["check_null_fields"]] if current_content != null else []
	return {"capture": {"current_content": current_content, "current_mod": current_mod, "current_file": current_file, "run": run_name}, "post_ops": post_ops, "ops": [["reads_add"]]}

# ContentParser.init() (N2788,
# ContentParser.java:982-995): walk every
# ContentType in order, skip empty ones, put
# the precomputed base class to type mapping;
# a later put overwrites the same base class.
# Frame: per-type empty flag and walked base
# class precomputed.
static func source_content_parser_init_state(types: Array) -> Dictionary:
	var content_types: Dictionary = {}
	var put_order: Array = []
	var visited: Array = []
	for entry in types:
		visited.append(entry.get("type_name"))
		if not entry.get("empty", false):
			content_types[entry.get("base_class")] = entry.get("type_name")
			put_order.append(entry.get("type_name"))
	return {"content_types": content_types, "put_order": put_order, "visited": visited}

# ContentParser.attempt(Runnable) (N2745,
# ContentParser.java:997-1004): on throw, delegate
# to the sibling mark_error_content function; a
# null currentContent rethrows as in Java.
static func source_content_parser_attempt_state(current_content: Variant, run_throws: bool, error: Dictionary) -> Dictionary:
	if not run_throws:
		var minfo: Variant = current_content.get("minfo") if current_content != null else null
		return {"ran": true, "throws": false, "marked": false, "dispatch": null, "log_message": null, "minfo": minfo, "errored_content": null}
	if current_content == null:
		return {"ran": true, "throws": true, "marked": false, "dispatch": null, "log_message": null, "minfo": null, "errored_content": null}
	var marked: Dictionary = source_content_parser_mark_error_content_state(current_content, error)
	marked["ran"] = true
	marked["throws"] = false
	return marked

# ContentParser.finishParsing() (N2745,
# ContentParser.java:1006-1014): attempt reads
# then postreads via the sibling attempt function,
# clear all three queues, null currentMod/File.
static func source_content_parser_finish_parsing_state(reads: Array, postreads: Array) -> Dictionary:
	var attempted: Array = []
	var marked: Array = []
	for entry in reads + postreads:
		attempted.append(entry.get("name"))
		var result: Dictionary = source_content_parser_attempt_state(entry.get("current_content"), entry.get("run_throws", false), entry.get("error", {}))
		if result.get("marked"):
			marked.append(entry.get("name"))
	return {"attempted": attempted, "marked": marked, "reads": [], "postreads": [], "to_be_parsed": [], "current_mod": null, "current_file": null, "ops": [["reads_each_attempt"], ["postreads_each_attempt"], ["reads_clear"], ["postreads_clear"], ["to_be_parsed_clear"]]}

# ContentParser.parse(LoadedMod, String, String,
# Fi, ContentType) (N2822, ContentParser.java:
# 1024-1054): checkInit first; hash escaping
# only for the json extension; current file/mod
# set before fromJson and left set on either
# SerializationException throw (exact messages
# built in GD); locate evaluated only when
# patching is allowed; minfo.mod set only when
# not located; context cleared last on success.
# Frame: descriptor, callee results precomputed.
static func source_content_parser_parse_state(mod_name: String, name: String, json: String, file_name: String, file_extension: String, type_name: String, raw_is_json_value: bool, parser_registered: bool, allow_patching: bool, located_content: Variant, parsed_content: Variant) -> Dictionary:
	var ops: Array = [["check_init"]]
	var transformed: String = json
	if file_extension == "json":
		transformed = json.replace("#", "\\#")
	ops.append(["set_current_file", file_name])
	ops.append(["set_current_mod", mod_name])
	ops.append(["from_json", transformed])
	if not raw_is_json_value:
		return {"result": null, "json_transformed": transformed, "located": false, "locate_checked": false, "throws": true, "error_message": "Content JSON must be an object, not a single value.", "minfo_mod_set": false, "current_mod_after": mod_name, "current_file_after": file_name, "ops": ops}
	if not parser_registered:
		return {"result": null, "json_transformed": transformed, "located": false, "locate_checked": false, "throws": true, "error_message": "No parsers for content type '" + type_name + "'", "minfo_mod_set": false, "current_mod_after": mod_name, "current_file_after": file_name, "ops": ops}
	var locate_checked: bool = allow_patching
	var located: bool = false
	if allow_patching:
		ops.append(["locate", type_name, name])
		located = located_content != null
	ops.append(["parser_parse", mod_name, name])
	ops.append(["set_source_file", file_name])
	ops.append(["to_be_parsed_add", parsed_content])
	var minfo_mod_set: bool = false
	if not located:
		ops.append(["set_minfo_mod", mod_name])
		minfo_mod_set = true
	ops.append(["clear_current_mod"])
	ops.append(["clear_current_file"])
	return {"result": parsed_content, "json_transformed": transformed, "located": located, "locate_checked": locate_checked, "throws": false, "error_message": null, "minfo_mod_set": minfo_mod_set, "current_mod_after": null, "current_file_after": null, "ops": ops}

# ContentParser.checkInit() (N2745,
# ContentParser.java:1056-1060): init descriptor
# only when contentTypes is empty.
static func source_content_parser_check_init_state(content_types_empty: bool) -> Dictionary:
	if content_types_empty:
		return {"initialized": true, "ops": [["init"]]}
	return {"initialized": false, "ops": []}

# ContentParser.markError(Content, LoadedMod, Fi,
# Throwable) (N2708, ContentParser.java:1062-1072):
#     public void markError(Content content, LoadedMod mod, Fi file, Throwable error){
#         Log.err("Error loading content: " + file, error);
#         content.minfo.mod = mod;
#         content.minfo.sourceFile = file;
#         content.minfo.error = makeError(error, file);
#         content.minfo.baseError = error;
#         if(mod != null){
#             mod.erroredContent.add(content);
#         }
#     }
# Frame: Log descriptor, never invoked; file is a
# {name, path} Fi descriptor (path is the Fi
# toString in the log message, name feeds
# makeError); error text from the sibling
# make_error function; errored_content appends the
# content token only when mod is non-null, else
# null. Inputs are never mutated.
static func source_content_parser_mark_error_state(content: Dictionary, mod: Variant, file: Dictionary, error: Dictionary) -> Dictionary:
	var minfo: Dictionary = {"mod": mod, "source_file": file, "error": source_content_parser_make_error_state(error, file.get("name", "")).get("error_text"), "base_error": error}
	var errored_content: Variant = null
	if mod != null:
		errored_content = mod.get("errored_content", []).duplicate()
		errored_content.append(content.get("token"))
	return {"marked": true, "dispatch": "err", "log_message": "Error loading content: " + file.get("path", ""), "minfo": minfo, "errored_content": errored_content}

# ContentParser.markError(Content, Throwable)
# (N2708, ContentParser.java:1074-1078):
#     public void markError(Content content, Throwable error){
#         if(content.minfo != null && !content.hasErrored()){
#             markError(content, content.minfo.mod, content.minfo.sourceFile, error);
#         }
#     }
# Frame: hasErrored() is minfo.error != null
# (Content.java:54-56); guard first, then delegate
# to the sibling 4-arg mark_error function.
# Otherwise a no-op descriptor with marked false.
static func source_content_parser_mark_error_content_state(content: Dictionary, error: Dictionary) -> Dictionary:
	var minfo: Variant = content.get("minfo")
	if minfo != null and minfo.get("error") == null:
		return source_content_parser_mark_error_state(content, minfo.get("mod"), minfo.get("source_file"), error)
	return {"marked": false, "dispatch": null, "log_message": null, "minfo": minfo, "errored_content": null}

# ContentParser.makeError(Throwable, Fi) (N2708,
# ContentParser.java:1080-1098):
#     private String makeError(Throwable t, Fi file){
#         StringBuilder builder = new StringBuilder();
#         builder.append("[lightgray]").append("File: ").append(file.name()).append("[]\n\n");
#         if(t.getMessage() != null && t instanceof JsonParseException){
#             builder.append("[accent][[JsonParse][] ").append(":\n").append(t.getMessage());
#         }else if(t instanceof NullPointerException){
#             builder.append(Strings.neatError(t));
#         }else{
#             Seq<Throwable> causes = Strings.getCauses(t);
#             for(Throwable e : causes){ ... }
#         }
#         return builder.toString();
#     }
# Frame: error descriptor carries message,
# is_json_parse, is_npe, the precomputed causes
# list of [simple_name, message] pairs
# (Strings.getCauses) and the precomputed
# neat_error (Strings.neatError); file_name is
# the precomputed Fi.name(). GD strips every
# Exception from simple names and every
# mindustry./arc. prefix from cause messages.
static func source_content_parser_make_error_state(error: Dictionary, file_name: String) -> Dictionary:
	var text: String = "[lightgray]File: " + file_name + "[]\n\n"
	if error.get("message") != null and error.get("is_json_parse", false):
		text += "[accent][[JsonParse][] :\n" + error.get("message")
	elif error.get("is_npe", false):
		text += error.get("neat_error", "")
	else:
		for cause in error.get("causes", []):
			var cause_message: Variant = cause[1]
			text += "[accent][[" + cause[0].replace("Exception", "") + "][] " + (cause_message.replace("mindustry.", "").replace("arc.", "") if cause_message != null else "") + "\n"
	return {"error_text": text}

# ContentParser.locate(ContentType, String)
# (N2745, ContentParser.java:1100-1103): vanilla
# first; fallback is mod-name, or the plain name
# again when currentMod is null. Null allowed.
static func source_content_parser_locate_state(type_name: String, name: String, current_mod_name: Variant, lookup: Dictionary) -> Dictionary:
	var first: Variant = lookup.get(name)
	if first != null:
		return {"content": first, "queried_names": [name]}
	var fallback: String = name if current_mod_name == null else current_mod_name + "-" + name
	return {"content": lookup.get(fallback), "queried_names": [name, fallback]}

# ContentParser.locateAny(String) (N2745,
# ContentParser.java:1105-1113): walk
# ContentType.all in enum order via the sibling
# locate function, stop at the first hit.
static func source_content_parser_locate_any_state(name: String, current_mod_name: Variant, lookup_by_type: Dictionary) -> Dictionary:
	var queried: Array = []
	for type_name in ["item", "block", "mech_UNUSED", "bullet", "liquid", "status", "unit", "weather", "effect_UNUSED", "sector", "loadout_UNUSED", "typeid_UNUSED", "error", "planet", "ammo_UNUSED", "team", "unitCommand", "unitStance"]:
		queried.append(type_name)
		var out: Variant = source_content_parser_locate_state(type_name, name, current_mod_name, lookup_by_type.get(type_name, {})).get("content")
		if out != null:
			return {"content": out, "found_type": type_name, "queried_types": queried}
	return {"content": null, "found_type": null, "queried_types": queried}

# ContentParser.parseMeshes(Planet, JsonValue)
# (N2788, ContentParser.java:1115-1122): one
# parseMesh per array element in index order.
# Frame: per-element parseMesh results
# precomputed, identity passthrough, planet
# token in each op.
static func source_content_parser_parse_meshes_state(planet: Variant, meshes: Array) -> Dictionary:
	var visited: Array = []
	var ops: Array = []
	for i in meshes.size():
		visited.append(i)
		ops.append(["parse_mesh", planet, i])
	return {"meshes": meshes.duplicate(), "visited": visited, "ops": ops}

# ContentParser.parseMesh(Planet, JsonValue)
# (N2807, ContentParser.java:1124-1159): array
# data wraps the precomputed parseMeshes result
# in a MultiMesh; otherwise the capitalized type
# name switches over the five mesh kinds with
# Java defaults, and anything else throws the
# exact Java message. Frame: JsonValue fields
# precomputed as a values dictionary, nested
# parseMesh/parseMeshes/readValue results
# precomputed; hex colors parsed in GD exactly
# like arc Color.valueOf (alpha 255 unless
# eight hex digits).
static func source_content_parser_parse_mesh_single_state(planet: Variant, data: Dictionary) -> Dictionary:
	if data.get("is_array", false):
		return {"mesh": {"type": "MultiMesh", "planet": planet, "meshes": data.get("array_meshes")}, "throws": false, "error_message": null, "ops": [["parse_meshes", planet]]}
	var values: Dictionary = data.get("values", {})
	var raw_type: String = values.get("type", "NoiseMesh")
	var tname: String = ""
	for i in raw_type.length():
		var c: String = raw_type[i]
		if c == "_" or c == "-":
			tname += " "
		elif i == 0 or raw_type[i - 1] == "_" or raw_type[i - 1] == "-":
			tname += c.to_upper()
		else:
			tname += c
	var ops: Array = [["capitalize", raw_type]]
	if tname == "NoiseMesh":
		var color_fallback: String = values.get("color", "ffffff")
		var color1: Array = _content_parser_hex_color(values.get("color1", color_fallback))
		var color2: Array = _content_parser_hex_color(values.get("color2", color_fallback))
		if color1.is_empty() or color2.is_empty():
			return {"mesh": null, "throws": true, "error_message": "NumberFormatException", "ops": ops}
		return {"mesh": {"type": "NoiseMesh", "planet": planet, "seed": int(values.get("seed", 0)), "divisions": int(values.get("divisions", 1)), "radius": float(values.get("radius", 1.0)), "octaves": int(values.get("octaves", 1)), "persistence": float(values.get("persistence", 0.5)), "scale": float(values.get("scale", 1.0)), "mag": float(values.get("mag", 0.5)), "color1": color1, "color2": color2, "color_oct": int(values.get("colorOct", 1)), "color_persistence": float(values.get("colorPersistence", 0.5)), "color_scale": float(values.get("colorScale", 1.0)), "color_threshold": float(values.get("colorThreshold", 0.5))}, "throws": false, "error_message": null, "ops": ops}
	if tname == "SunMesh":
		var cvals: Variant = data.get("colors")
		if cvals == null:
			return {"mesh": null, "throws": true, "error_message": "NullPointerException", "ops": ops}
		var colors: Array = []
		for hex in cvals:
			var parsed: Array = _content_parser_hex_color(hex)
			if parsed.is_empty():
				return {"mesh": null, "throws": true, "error_message": "NumberFormatException", "ops": ops}
			colors.append(parsed)
		return {"mesh": {"type": "SunMesh", "planet": planet, "divisions": int(values.get("divisions", 1)), "octaves": int(values.get("octaves", 1)), "persistence": float(values.get("persistence", 0.5)), "scl": float(values.get("scl", 1.0)), "pow": float(values.get("pow", 1.0)), "mag": float(values.get("mag", 0.5)), "color_scale": float(values.get("colorScale", 1.0)), "colors": colors}, "throws": false, "error_message": null, "ops": ops}
	if tname == "HexSkyMesh":
		var color: Array = _content_parser_hex_color(values.get("color", "ffffff"))
		if color.is_empty():
			return {"mesh": null, "throws": true, "error_message": "NumberFormatException", "ops": ops}
		return {"mesh": {"type": "HexSkyMesh", "planet": planet, "seed": int(values.get("seed", 0)), "speed": float(values.get("speed", 0.0)), "radius": float(values.get("radius", 1.0)), "divisions": int(values.get("divisions", 3)), "color": color, "octaves": int(values.get("octaves", 1)), "persistence": float(values.get("persistence", 0.5)), "scale": float(values.get("scale", 1.0)), "thresh": float(values.get("thresh", 0.5))}, "throws": false, "error_message": null, "ops": ops}
	if tname == "MultiMesh":
		ops.append(["parse_meshes", planet])
		return {"mesh": {"type": "MultiMesh", "planet": planet, "meshes": data.get("meshes")}, "throws": false, "error_message": null, "ops": ops}
	if tname == "MatMesh":
		ops.append(["parse_mesh", planet])
		ops.append(["read_value", "Mat3D"])
		return {"mesh": {"type": "MatMesh", "planet": planet, "mesh": data.get("mesh"), "mat": data.get("mat")}, "throws": false, "error_message": null, "ops": ops}
	return {"mesh": null, "throws": true, "error_message": "Unknown mesh type: " + tname, "ops": ops}


# arc Color.valueOf hex parse for the mesh
# colors above: optional leading hash, RRGGBB
# with alpha 255 unless eight hex digits;
# empty result marks the Java parse failure.
static func _content_parser_hex_color(hex: String) -> Array:
	var offset: int = 1 if hex.begins_with("#") else 0
	if hex.length() - offset < 6:
		return []
	var parts: Array = []
	for start in [offset, offset + 2, offset + 4]:
		var chunk: String = hex.substr(start, 2)
		if not chunk.is_valid_hex_number():
			return []
		parts.append(chunk.hex_to_int() / 255.0)
	if hex.length() - offset == 8:
		var alpha_chunk: String = hex.substr(offset + 6, 2)
		if not alpha_chunk.is_valid_hex_number():
			return []
		parts.append(alpha_chunk.hex_to_int() / 255.0)
	else:
		parts.append(1.0)
	return parts


# ContentParser.parseProgressOp(PartProgress,
# String, JsonValue) (N2807,
# ContentParser.java:1161-1182): the op switch
# with Java argument defaults; add/mul/curve
# branch on field presence, sin defaults a
# missing offset to zero, and a required float
# field that is absent throws like the Java
# JsonValue read. Frame: JsonValue fields
# precomputed as a values dictionary, nested
# readValue results precomputed.
static func source_content_parser_parse_progress_op_state(base: Variant, op: String, data: Dictionary) -> Dictionary:
	var values: Dictionary = data.get("values", {})
	var args: Array = []
	var required: Array = []
	match op:
		"inv", "slope", "clamp":
			pass
		"delay", "shorten", "mod":
			required = ["amount"]
		"sustain":
			required = ["sustain"]
		"compress":
			required = ["start", "end"]
		"add", "mul":
			required = ["amount"] if values.has("amount") else []
		"blend":
			required = ["amount"]
		"min":
			pass
		"sin":
			required = ["scl", "mag"]
		"absin":
			required = ["scl", "mag"]
		"loop":
			required = ["time"]
		"curve":
			required = [] if values.has("interp") else ["offset", "duration"]
		_:
			return {"progress": null, "throws": true, "error_message": "Unknown operation '" + op + "', check PartProgress class for a list of methods.", "ops": [["switch", op]]}
	for field in required:
		if not values.has(field):
			return {"progress": null, "throws": true, "error_message": "NullPointerException", "ops": [["get_float", field]]}
	match op:
		"delay", "shorten", "mod":
			args = [float(values.get("amount"))]
		"sustain":
			args = [float(values.get("offset", 0.0)), float(values.get("grow", 0.0)), float(values.get("sustain"))]
		"compress":
			args = [float(values.get("start")), float(values.get("end"))]
		"add", "mul":
			args = [float(values.get("amount"))] if values.has("amount") else [data.get("other")]
		"blend":
			args = [data.get("other"), float(values.get("amount"))]
		"min":
			args = [data.get("other")]
		"sin":
			args = [float(values.get("offset")) if values.has("offset") else 0.0, float(values.get("scl")), float(values.get("mag"))]
		"absin":
			args = [float(values.get("scl")), float(values.get("mag"))]
		"loop":
			args = [float(values.get("time"))]
		"curve":
			args = [data.get("interp")] if values.has("interp") else [float(values.get("offset")), float(values.get("duration"))]
	return {"progress": {"base": base, "op": op, "args": args}, "throws": false, "error_message": null, "ops": [[op, base]]}


# ContentParser reflect small (N2759, batch C8-56,
# research C8-37 SLOT-B2 -- Tier B). The six
# functions below sit in Java order after locateAny
# (1105) and before warn (1462): make (1194),
# supply (1204), resolveController (1219),
# field(JsonValue) (1225), field(String) (1230),
# fieldOpt (1239). Frame: constructor/field lookup
# results precomputed, descriptor ops in Java order
# truncated at the throw point, identity passthrough.
# The anonymous Json resolveClass/newInstance and
# make(Class) at 1185 are NOT in this slot.

# ContentParser.make(Class<T>) (N2788,
# ContentParser.java:1184-1192): no-arg
# constructor lookup, setAccessible,
# newInstance(); every failure wraps in
# RuntimeException. Own body, not a delegate
# to the String overload below. Frame:
# constructor-found/instance precomputed.
static func source_content_parser_make_class_state(type_name: String, constructor_found: bool, instance: Variant, instance_throws: bool) -> Dictionary:
	var ops: Array = [["get_declared_constructor", type_name]]
	if not constructor_found:
		return {"instance": null, "throws": true, "ops": ops}
	ops.append(["set_accessible", true])
	ops.append(["new_instance"])
	if instance_throws:
		return {"instance": null, "throws": true, "ops": ops}
	return {"instance": instance, "throws": false, "ops": ops}

# ContentParser.make(Class<T>, String) (N2759,
# ContentParser.java:1194-1202): String-constructor
# lookup, setAccessible, newInstance(name); every
# failure wraps in RuntimeException. Frame:
# constructor_found/instance precomputed.
static func source_content_parser_make_state(type_name: String, name: Variant, constructor_found: bool, instance: Variant, instance_throws: bool) -> Dictionary:
	var ops: Array = [["get_declared_constructor", type_name, "String"]]
	if not constructor_found:
		return {"instance": null, "throws": true, "ops": ops}
	ops.append(["set_accessible", true])
	ops.append(["new_instance", name])
	if instance_throws:
		return {"instance": null, "throws": true, "ops": ops}
	return {"instance": instance, "throws": false, "ops": ops}

# ContentParser.supply(Class<T>) (N2759,
# ContentParser.java:1204-1217): no-arg constructor
# lookup, then a provider lambda whose newInstance
# failure wraps when invoked. Unlike make, Java
# supply never calls setAccessible. Frame: provider
# descriptor binds the precomputed instance and the
# lambda instance_throws flag.
static func source_content_parser_supply_state(type_name: String, constructor_found: bool, instance: Variant, instance_throws: bool) -> Dictionary:
	var ops: Array = [["get_declared_constructor", type_name]]
	if not constructor_found:
		return {"provider": null, "throws": true, "ops": ops}
	return {"provider": {"type_name": type_name, "instance": instance, "instance_throws": instance_throws}, "throws": false, "ops": ops}

# ContentParser.resolveController(String) (N2759,
# ContentParser.java:1219-1223): supply the class
# resolve(type, FlyingAI.class) returns, then hand
# back controller::get. Frame: the resolve result
# arrives as a precomputed class descriptor; GD
# ContentParser.resolve(String) (N2775,
# ContentParser.java:1425-1427): delegate
# descriptor resolve(base, null), def pinned null,
# base verbatim; resolved callee result by
# identity. Overload bodies are other methods.
static func source_content_parser_resolve_state(base: String, resolved: Variant) -> Dictionary:
	return {"resolved": resolved, "ops": [["resolve", base, null]]}

# delegates to the supply sibling above.
static func source_content_parser_resolve_controller_state(type: String, resolved: Dictionary) -> Dictionary:
	var supplied: Dictionary = source_content_parser_supply_state(resolved.get("type_name", ""), resolved.get("constructor_found", false), resolved.get("instance"), resolved.get("instance_throws", false))
	var ops: Array = [["resolve", type, "FlyingAI"]]
	ops.append_array(supplied.get("ops"))
	return {"controller": supplied.get("provider"), "throws": supplied.get("throws"), "ops": ops}

# ContentParser.field(Class<?>, JsonValue) (N2759,
# ContentParser.java:1225-1227): delegate to the
# field(Class, String) sibling with value.asString()
# precomputed as name.
static func source_content_parser_field_value_state(type_name: String, simple_name: String, name: String, field_found: bool, field_value: Variant, error_message: Variant) -> Dictionary:
	return source_content_parser_field_state(type_name, simple_name, name, field_found, field_value, error_message)

# ContentParser.field(Class<?>, String) (N2759,
# ContentParser.java:1230-1238): static field read;
# a null value throws IllegalArgumentException with
# the exact Java message, every failure wraps.
# Frame: field_found/value precomputed, GD builds
# the not-found message, a missing field passes the
# precomputed wrapped message through.
static func source_content_parser_field_state(type_name: String, simple_name: String, name: String, field_found: bool, field_value: Variant, error_message: Variant) -> Dictionary:
	var ops: Array = [["get_field", type_name, name]]
	if not field_found:
		return {"value": null, "throws": true, "error_message": error_message, "ops": ops}
	ops.append(["get", null])
	if field_value == null:
		return {"value": null, "throws": true, "error_message": simple_name + ": not found: '" + name + "'", "ops": ops}
	return {"value": field_value, "throws": false, "error_message": null, "ops": ops}

# ContentParser.fieldOpt(Class<?>, JsonValue)
# (N2759, ContentParser.java:1239-1245): static
# field read where every failure returns null.
# Frame: value.asString() and the value precomputed.
static func source_content_parser_field_opt_state(type_name: String, name: String, field_found: bool, field_value: Variant) -> Dictionary:
	var ops: Array = [["get_field", type_name, name]]
	if not field_found:
		return {"value": null, "throws": false, "ops": ops}
	ops.append(["get", null])
	return {"value": field_value, "throws": false, "ops": ops}

# ContentParser.checkNullFields(Object) (N2807,
# ContentParser.java:1247-1263): null, Number,
# String, already-queued and arc-package objects
# return at once; otherwise each non-primitive
# field must be nullable-annotated, non-null or
# an implicitly nullable TextureRegion type, and
# the first violation throws the exact Java
# message wrapped in a RuntimeException. Frame:
# object and field descriptors precomputed.
static func source_content_parser_check_null_fields_state(object: Dictionary) -> Dictionary:
	if object.get("is_null", false) or object.get("is_number", false) or object.get("is_string", false) or object.get("in_to_be_parsed", false) or String(object.get("class_name", "")).begins_with("arc."):
		return {"throws": false, "error_message": null, "checked": [], "ops": []}
	var checked: Array = []
	for field in object.get("fields", []):
		checked.append(field.get("name"))
		if field.get("get_throws", false):
			return {"throws": true, "error_message": "java.lang.RuntimeException: " + String(field.get("error_message", "")), "checked": checked, "ops": [["get_field", field.get("name")]]}
		if field.get("primitive", false):
			continue
		var implicit: Array = ["TextureRegion", "TextureRegion[]", "TextureRegion[][]", "TextureRegion[][][]"]
		if not field.get("nullable", false) and field.get("value_null", false) and not implicit.has(field.get("type_name")):
			var owner: String = object.get("super_simple_name") if object.get("is_anonymous", false) else object.get("simple_name")
			var message: String = "'" + String(field.get("name")) + "' in " + owner + " is missing! " + String(object.get("object_string", "")) + "." + String(field.get("name")) + " cannot be null."
			return {"throws": true, "error_message": "java.lang.RuntimeException: " + message, "checked": checked, "ops": [["get_field", field.get("name")]]}
	return {"throws": false, "error_message": null, "checked": checked, "ops": [["get_fields", object.get("class_name")]]}


# ContentParser.readFields(Object, JsonValue,
# boolean) (N2807, ContentParser.java:1265-1268):
# stripType removes the type key first, then the
# two-argument sibling runs; its precomputed
# result passes through by identity. Frame:
# JsonValue keys precomputed, input untouched.
static func source_content_parser_read_fields_strip_state(object: Variant, json_map: Dictionary, strip_type: bool, result: Variant) -> Dictionary:
	var keys: Array = json_map.get("keys", []).duplicate()
	var ops: Array = []
	if strip_type:
		keys.erase("type")
		ops.append(["remove", "type"])
	ops.append(["read_fields", object])
	return {"result": result, "keys": keys, "ops": ops}


# ContentParser.readFields(Object, JsonValue)
# (N2852, ContentParser.java:1270-1422): a
# non-object map throws before anything is
# removed; the research key is removed and
# the object leaves toBeParsed before fields
# are read; unknown fields warn or throw by
# ignoreUnknownFields; add-object children
# merge into Seq/ObjectSet fields, add:true
# merges into map fields (field.get repeats
# per instanceof leg), everything else sets;
# field errors wrap with exact traces; an
# unlockable research entry queues the tech
# node postread modeled as postread_ops.
# Frame: child/metadata/research descriptors
# and callee results precomputed.
static func source_content_parser_read_fields_state(object_name: Variant, type_name: String, type_simple_name: String, json_is_object: bool, json_repr: String, research: Variant, children: Array, ignore_unknown_fields: bool, current_content_source: Variant, allow_patching: bool, current_file: Variant, is_unlockable: bool, unlock_name: Variant, unlock_kind: Variant, current_mod_name: Variant, current_mod: Variant, last_node: Variant, node_parent: Variant, node_objectives_contains_produce: bool, parent_found: Variant, parent_planet: Variant, parent_children_contains: bool, research_requirements_result: Variant, planet_find_result: Variant, map_fallback_name: Variant) -> Dictionary:
	var ops: Array = []
	var applied: Array = []
	if not json_is_object:
		return {"throws": true, "error_kind": "serialization", "error_message": "Expecting an object, but found: '" + json_repr + "'", "error_traces": [], "ops": ops, "applied": applied, "research_removed": false, "to_be_parsed_removed": false, "returned_early": false, "postread_added": false, "node": null, "postread_ops": []}
	ops.append(["remove", "research"])
	ops.append(["to_be_parsed_remove", object_name])
	ops.append(["get_fields", type_name])
	for child in children:
		var child_name: String = String(child.get("name"))
		ops.append(["fields_get", child_name.replace(" ", "_")])
		var metadata: Variant = child.get("metadata")
		if metadata == null:
			if ignore_unknown_fields:
				var prefix: String = "" if current_content_source == null else "[" + String(current_content_source) + "]: "
				ops.append(["warn", prefix + "Unknown field '" + child_name + "' for class '" + type_simple_name + "'"])
				continue
			return {"throws": true, "error_kind": "serialization", "error_message": "Field not found: " + child_name + " (" + type_name + ")", "error_traces": [child.get("trace")], "ops": ops, "applied": applied, "research_removed": true, "to_be_parsed_removed": true, "returned_early": false, "postread_added": false, "node": null, "postread_ops": []}
		var field_name: String = String(metadata.get("field_name"))
		var field_type: String = String(metadata.get("field_type"))
		var read_result: Variant = metadata.get("read_result")
		var field_error: Variant = metadata.get("error")
		var add_branch: bool = child.get("is_object", false) and child.get("has_add", false) and (metadata.get("seq_assignable", false) or metadata.get("object_set_assignable", false))
		if add_branch:
			ops.append(["read_value", field_type, metadata.get("element_type"), "add", metadata.get("key_type")])
		else:
			var merge_map: bool = metadata.get("map_assignable", false) and child.get("has_add", false) and child.get("add_is_boolean", false) and child.get("add_boolean", false)
			if merge_map:
				ops.append(["remove", "add"])
			ops.append(["read_value", field_type, metadata.get("element_type"), child_name, metadata.get("key_type")])
		if field_error != null:
			var kind: String = String(field_error.get("kind"))
			if kind == "illegal_access":
				return {"throws": true, "error_kind": "serialization", "error_message": "Error accessing field: " + field_name + " (" + type_name + ")", "error_traces": [], "ops": ops, "applied": applied, "research_removed": true, "to_be_parsed_removed": true, "returned_early": false, "postread_added": false, "node": null, "postread_ops": []}
			if kind == "serialization":
				return {"throws": true, "error_kind": "serialization", "error_message": field_error.get("message"), "error_traces": [field_name + " (" + type_name + ")"], "ops": ops, "applied": applied, "research_removed": true, "to_be_parsed_removed": true, "returned_early": false, "postread_added": false, "node": null, "postread_ops": []}
			return {"throws": true, "error_kind": "serialization", "error_message": field_error.get("message"), "error_traces": [child.get("trace"), field_name + " (" + type_name + ")"], "ops": ops, "applied": applied, "research_removed": true, "to_be_parsed_removed": true, "returned_early": false, "postread_added": false, "node": null, "postread_ops": []}
		ops.append(["get_field", field_name])
		var field_obj_kind: Variant = metadata.get("field_obj_kind")
		if add_branch:
			if field_obj_kind == "ObjectSet" or field_obj_kind == "Seq":
				applied.append(["add_all", field_obj_kind, field_name, read_result])
			else:
				return {"throws": true, "error_kind": "serialization", "error_message": "This should be impossible", "error_traces": [field_name + " (" + type_name + ")"], "ops": ops, "applied": applied, "research_removed": true, "to_be_parsed_removed": true, "returned_early": false, "postread_added": false, "node": null, "postread_ops": []}
		else:
			var merge_map2: bool = metadata.get("map_assignable", false) and child.get("has_add", false) and child.get("add_is_boolean", false) and child.get("add_boolean", false)
			if merge_map2 and (field_obj_kind == "ObjectMap" or field_obj_kind == "ObjectIntMap" or field_obj_kind == "ObjectFloatMap"):
				ops.append(["get_field", field_name])
				if field_obj_kind != "ObjectMap":
					ops.append(["get_field", field_name])
					if field_obj_kind != "ObjectIntMap":
						ops.append(["get_field", field_name])
				applied.append(["put_all", field_obj_kind, field_name, read_result])
			else:
				applied.append(["set", field_name, read_result])
	if is_unlockable and research != null:
		if not allow_patching:
			var file_text: String = "null" if current_file == null else String(current_file)
			ops.append(["warn", "Modifying the tech tree is not allowed (" + file_text + ")"])
			return {"throws": false, "error_kind": null, "error_message": null, "error_traces": [], "ops": ops, "applied": applied, "research_removed": true, "to_be_parsed_removed": true, "returned_early": true, "postread_added": false, "node": null, "postread_ops": []}
		var research_name: Variant = null
		var custom_requirements: Variant = null
		if research.get("is_string", false):
			research_name = research.get("as_string")
		else:
			research_name = research.get("parent")
			if research.get("has_requirements", false):
				ops.append(["read_value", "ItemStack[]", "requirements"])
				custom_requirements = research.get("requirements_result")
		ops.append(["find_last_node", unlock_name])
		if last_node != null:
			ops.append(["remove_node", last_node])
		var node: Dictionary = {"parent": null, "content": unlock_name, "requirements": "empty" if custom_requirements == null else custom_requirements, "research_name": research_name, "custom_requirements": custom_requirements}
		ops.append(["new_tech_node", unlock_name, node.get("requirements")])
		ops.append(["postreads_add", unlock_name, current_mod, current_file])
		var postread_ops: Array = [["set_current", unlock_name, current_mod, current_file]]
		if research.get("has_objectives", false):
			postread_ops.append(["read_value", "Objective[]", "objectives"])
			postread_ops.append(["objectives_add_all", research.get("objectives_result")])
		if (unlock_kind == "Item" or unlock_kind == "Liquid") and not node_objectives_contains_produce:
			postread_ops.append(["objectives_add_produce", unlock_name])
		if node_parent != null:
			postread_ops.append(["parent_children_remove", node_parent])
		if custom_requirements == null:
			postread_ops.append(["setup_requirements", research_requirements_result])
		if research.get("has_planet", false):
			postread_ops.append(["find", "planet", research.get("planet")])
			postread_ops.append(["set_planet", planet_find_result])
		if research.get("root", false):
			var root_name: Variant = research.get("name") if research.get("name") != null else unlock_name
			postread_ops.append(["set_root", root_name, research.get("requires_unlock", false)])
			postread_ops.append(["roots_add", unlock_name])
		elif research_name != null:
			var mod_text: String = "null" if current_mod_name == null else String(current_mod_name)
			postread_ops.append(["find_parent", [research_name, mod_text + "-" + String(research_name), map_fallback_name]])
			if parent_found == null:
				postread_ops.append(["warn", "Content '" + String(research_name) + "' isn't in the tech tree, but '" + String(unlock_name) + "' requires it to be researched."])
			else:
				if not parent_children_contains:
					postread_ops.append(["parent_children_add", parent_found])
				postread_ops.append(["set_parent", parent_found])
				postread_ops.append(["set_planet", parent_planet])
		else:
			postread_ops.append(["warn", String(unlock_name) + " is not a root node, and does not have a `parent: ` property. Ignoring."])
		return {"throws": false, "error_kind": null, "error_message": null, "error_traces": [], "ops": ops, "applied": applied, "research_removed": true, "to_be_parsed_removed": true, "returned_early": false, "postread_added": true, "node": node, "postread_ops": postread_ops}
	return {"throws": false, "error_kind": null, "error_message": null, "error_traces": [], "ops": ops, "applied": applied, "research_removed": true, "to_be_parsed_removed": true, "returned_early": false, "postread_added": false, "node": null, "postread_ops": []}


# ContentParser.resolve(String, Class<T>) (N2807,
# ContentParser.java:1430-1432): delegate to the
# three-argument sibling with warn pinned true;
# the precomputed callee result by identity.
static func source_content_parser_resolve_def_state(base: Variant, def: Variant, resolved: Variant) -> Dictionary:
	return {"resolved": resolved, "ops": [["resolve", base, def, true]]}


# ContentParser.resolve(String, Class<T>, boolean)
# (N2807, ContentParser.java:1435-1460): an empty
# base with a default returns it at once; the
# class map is keyed by the capitalized base when
# it starts lowercase; dotted names try the raw
# class then the mod loader when resolution is
# allowed; otherwise the default returns with the
# exact warn call, or the exact
# IllegalArgumentException throws. A null base
# with no default dereferences like Java. Frame:
# class map and class-loading results
# precomputed.
static func source_content_parser_resolve_warn_state(base: Variant, def: Variant, warn: bool, classes: Dictionary, allow_class_resolution: bool, for_name: Dictionary, main_loader_for_name: Dictionary, current_file: Variant, current_mod_name: Variant) -> Dictionary:
	var ops: Array = []
	if (base == null or String(base).is_empty()) and def != null:
		return {"resolved": def, "throws": false, "error_message": null, "key": null, "ops": ops}
	if base == null:
		return {"resolved": null, "throws": true, "error_message": "NullPointerException", "key": null, "ops": ops}
	var base_text: String = String(base)
	var key: String = base_text
	if not base_text.is_empty() and base_text[0] == base_text[0].to_lower() and base_text[0] != base_text[0].to_upper():
		key = ""
		for i in base_text.length():
			var c: String = base_text[i]
			if c == "_" or c == "-":
				key += " "
			elif i == 0 or base_text[i - 1] == "_" or base_text[i - 1] == "-":
				key += c.to_upper()
			else:
				key += c
	ops.append(["classes_get", key])
	if classes.has(key):
		return {"resolved": classes.get(key), "throws": false, "error_message": null, "key": key, "ops": ops}
	if base_text.contains(".") and allow_class_resolution:
		ops.append(["for_name", base_text])
		if for_name.has(base_text):
			return {"resolved": for_name.get(base_text), "throws": false, "error_message": null, "key": key, "ops": ops}
		ops.append(["for_name_main_loader", base_text])
		if main_loader_for_name.has(base_text):
			return {"resolved": main_loader_for_name.get(base_text), "throws": false, "error_message": null, "key": key, "ops": ops}
	if def != null:
		if warn:
			var context: Variant = current_file if current_file != null else (current_mod_name if current_mod_name != null else "")
			ops.append(["warn", "[@] No type '" + base_text + "' found, defaulting to type '" + String(def) + "'", context])
		return {"resolved": def, "throws": false, "error_message": null, "key": key, "ops": ops}
	return {"resolved": null, "throws": true, "error_message": "Type not found: " + base_text, "key": key, "ops": ops}


# ContentParser.warn(String, Object...) (N2698,
# ContentParser.java:1462-1464):
#     void warn(String string, Object... format){
#         warnContext(currentContent, currentFile, string, format);
#     }
# Frame: current_content/current_file are the
# precomputed field tokens (null when unset);
# GD mirrors the delegation into the
# warn_context function. Nothing is logged.
# After parser (923) in Java order.
static func source_content_parser_warn_state(current_content: Variant, current_file: Variant, string: String, format: Array) -> Dictionary:
	return source_content_parser_warn_context_state(current_content, current_file, string, format)

# ContentParser.warnContext(Content, Fi,
# String, Object...) (N2698,
# ContentParser.java:1466-1468):
#     void warnContext(@Nullable Content currentContent, @Nullable Fi currentFile, String string, Object... format){
#         Log.warn(string, format);
#     }
# Frame: the Java body ignores the context
# parameters and only calls Log.warn; GD
# returns that argument descriptor verbatim,
# context tokens accepted but unused, exactly
# like Java. Nothing is logged.
static func source_content_parser_warn_context_state(current_content: Variant, current_file: Variant, string: String, format: Array) -> Dictionary:
	return {"dispatch": "warn", "string": string, "format": format}

# ContentParser.onNewInstance(Object, Class<?>)
# (N2775, ContentParser.java:1470): the Java body
# is empty, ported faithfully -- object/type
# descriptors by identity, ops always empty.
# After warnContext (1466) in Java order.
static func source_content_parser_on_new_instance_state(object: Variant, type: Variant) -> Dictionary:
	return {"object": object, "type": type, "ops": []}

# ContentParser.getJson() (N2775,
# ContentParser.java:1472-1475): check_init
# descriptor op pinned before the return; parser
# descriptor by identity. checkInit body is the
# already-ported sibling, not re-ported here.
static func source_content_parser_get_json_state(parser: Variant) -> Dictionary:
	return {"parser": parser, "ops": [["check_init"]]}
