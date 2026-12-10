extends RefCounted
class_name SourceDataPatcherState


# DataAssetCache / DataPatcher family (N2631, batch C8-31
# SLOT-A13 -- Tier A). Three accessors of mindustry.mod:
# DataAssetCache.has (DataAssetCache.java:38),
# DataPatcher.isPatched (DataPatcher.java:79) and
# DataPatcher.getAddedContent (DataPatcher.java:298).
# All inputs are precomputed frame values -- no live
# cache/patcher object is read. Function order follows
# the Java order within the family.
# (N2659, batch C8-36 SLOT-B8 -- Tier B, adds
# DataPatcher.copyArray (815) between checkField
# and FieldData.toString, in Java order.)


# DataAssetCache.has() (DataAssetCache.java:38-39):
#     public boolean has(String hash){
#         return get(hash) != null;
#     }
# Frame: get(String) is a map lookup (hashToFile.get,
# DataAssetCache.java:42-44); the frame hands the
# null-ness precomputed as `present`.
static func source_data_asset_cache_has_state(present: bool) -> Dictionary:
	return {"has": present}


# DataPatcher.isPatched() (DataPatcher.java:79-80):
#     public boolean isPatched(Object object){
#         return usedpatches.contains(object);
#     }
# Frame: usedpatches.contains(object) arrives
# precomputed as `patched`; GD only echoes it.
static func source_data_patcher_is_patched_state(patched: bool) -> Dictionary:
	return {"is_patched": patched}


# DataPatcher.getAddedContent() (DataPatcher.java:298-299):
#     public Seq<Content> getAddedContent(){
#         return addedContent;
#     }
# Frame: passthrough Array (the getBy/list
# precedent) -- the frame hands the live Seq as
# an Array and GD returns the same Array.
static func source_data_patcher_get_added_content_state(added_content: Array) -> Dictionary:
	return {"added_content": added_content}

# DataPatcher.resolve(Object, String, FieldData) (N2666, DataPatcher.java:684-743):
#     Object[] resolve(Object object, String field, @Nullable FieldData metadata) throws Exception{
#         if(object == null) return null;
#         if(object == root){
#             ContentType ctype = nameToType.get(field);
#             if(ctype == null){
#                 warn("Invalid content type: " + field);
#                 return null;
#             }
#             return new Object[]{Vars.content.getNamesBy(ctype), new FieldData(ObjectMap.class, MappableContent.class, String.class)};
#         }else if(object instanceof Seq<?> || object.getClass().isArray()){
#             int i = Strings.parseInt(field);
#             int length = object instanceof Seq s ? s.size : Array.getLength(object);
#             if(i == Integer.MIN_VALUE){
#                 warn("Invalid number for array access: '@'", field);
#                 return null;
#             }else if(i < 0 || i >= length){
#                 warn("Number outside of array bounds: '" + field + "' (length is " + length + ")");
#                 return null;
#             }
#             Object prev = object instanceof Seq s ? s.get(i) : Array.get(object, i);
#             reset(() -> {
#                 if(object instanceof Seq seq){
#                     seq.set(i, prev);
#                 }else{
#                     Array.set(object, i, prev);
#                 }
#             });
#             return new Object[]{prev, metadata != null ? new FieldData(object instanceof Seq<?> ? metadata.elementType : metadata.type.getComponentType(), null, null) : null};
#         }else if(object instanceof ObjectMap map){
#             Object key = convertKeyType(field, metadata.keyType);
#             if(key == null){
#                 warn("Null key: '@'", field);
#                 return null;
#             }
#             Object mapValue = map.get(key);
#             if(mapValue == null){
#                 warn("No key found: '@'", field);
#                 return null;
#             }
#             return new Object[]{mapValue, null};
#         }else{
#             Class<?> actualType = object.getClass();
#             if(actualType.isAnonymousClass()) actualType = actualType.getSuperclass();
#             var fields = parser.getJson().getFields(actualType);
#             var fdata = fields.get(field);
#             if(fdata != null){
#                 if(checkField(fdata.field)) return null;
#                 return new Object[]{fdata.field.get(object), new FieldData(fdata)};
#             }else{
#                 warn("Unknown field: '@' for '@'", field, actualType.getName());
#                 return null;
#             }
#         }
#     }
# Frame: the object kind arrives precomputed as `object_kind`
# ("null" / "root" / "seq" / "array" / "map" / "object") and
# every live lookup arrives precomputed with it: the content
# type + names for the root leg, the parsed index (arc
# Strings.parseInt returns Integer.MIN_VALUE when the field
# is not a number) + length + prev value for the Seq/array
# leg, the converted key (convertKeyType is F2, not ported
# here) + map value for the ObjectMap leg, and the field
# data {field_value, type_name, element_type_name,
# key_type_name} + the checkField result for the reflection
# leg. The metadata FieldData arrives folded into
# `seq_field_data` (null exactly when metadata is null) and
# into `converted_key`. GD only runs the branch decisions.
# The warn() lines are NOT dropped: each formats into the
# `warnings` list (Strings.format '@' substitution), and
# the "Field '@' cannot be edited." line is the checkField
# callee's warn as observed through resolve (N2651 models
# only the boolean). The reset() callback registered in the
# Seq/array leg is described as a `reset` descriptor
# {index, prev_value, is_seq} for the frame to apply.
# resolve (DataPatcher.java:684) sits after getAddedContent
# (DataPatcher.java:298) and before checkField (745) in
# Java order.
static func source_data_patcher_resolve_state(field: String, object_kind: String, content_type, content_names: Array, index: int, length: int, prev_value, is_seq: bool, seq_field_data, converted_key, map_value, field_data, field_cannot_edit: bool, actual_type_name: String) -> Dictionary:
	var warnings: Array = []
	if object_kind == "null":
		return {"result": null, "warnings": warnings, "reset": null}
	if object_kind == "root":
		if content_type == null:
			warnings.append("Invalid content type: " + field)
			return {"result": null, "warnings": warnings, "reset": null}
		return {"result": [content_names, {"type_name": "ObjectMap", "element_type_name": "MappableContent", "key_type_name": "String"}], "warnings": warnings, "reset": null}
	if object_kind == "seq" or object_kind == "array":
		if index == -2147483648:
			warnings.append("Invalid number for array access: '" + field + "'")
			return {"result": null, "warnings": warnings, "reset": null}
		if index < 0 or index >= length:
			warnings.append("Number outside of array bounds: '" + field + "' (length is " + str(length) + ")")
			return {"result": null, "warnings": warnings, "reset": null}
		return {"result": [prev_value, seq_field_data], "warnings": warnings, "reset": {"index": index, "prev_value": prev_value, "is_seq": is_seq}}
	if object_kind == "map":
		if converted_key == null:
			warnings.append("Null key: '" + field + "'")
			return {"result": null, "warnings": warnings, "reset": null}
		if map_value == null:
			warnings.append("No key found: '" + field + "'")
			return {"result": null, "warnings": warnings, "reset": null}
		return {"result": [map_value, null], "warnings": warnings, "reset": null}
	if field_data == null:
		warnings.append("Unknown field: '" + field + "' for '" + actual_type_name + "'")
		return {"result": null, "warnings": warnings, "reset": null}
	if field_cannot_edit:
		warnings.append("Field '" + field + "' cannot be edited.")
		return {"result": null, "warnings": warnings, "reset": null}
	return {"result": [field_data.get("field_value"), {"type_name": field_data.get("type_name"), "element_type_name": field_data.get("element_type_name"), "key_type_name": field_data.get("key_type_name")}], "warnings": warnings, "reset": null}

# DataPatcher.checkField(Field) (N2651, DataPatcher.java:745-751):
#     boolean checkField(Field field){
#         if(field.isAnnotationPresent(NoPatch.class) || field.getDeclaringClass().isAnnotationPresent(NoPatch.class)){
#             warn("Field '@' cannot be edited.", field);
#             return true;
#         }
#         return false;
#     }
# Frame: the two @NoPatch annotation-presence checks
# are precomputed bools (no live reflection in GD);
# GD only ORs them. The `warn` call is NOT modeled.
# Eighth of the thirteen N2651 bundled methods
# (DataPatcher.java:745), after getAddedContent
# (DataPatcher.java:298) in Java order.
static func source_data_patcher_check_field_state(field_has_no_patch: bool, declaring_class_has_no_patch: bool) -> Dictionary:
	return {"cannot_edit": field_has_no_patch or declaring_class_has_no_patch}

# DataPatcher.copyArray(Object) (DataPatcher.java:815-825):
#     static Object copyArray(Object object){
#         if(object instanceof int[] i) return i.clone();
#         else if(object instanceof long[] i) return i.clone();
#         else if(object instanceof short[] i) return i.clone();
#         else if(object instanceof byte[] i) return i.clone();
#         else if(object instanceof boolean[] i) return i.clone();
#         else if(object instanceof char[] i) return i.clone();
#         else if(object instanceof float[] i) return i.clone();
#         else if(object instanceof double[] i) return i.clone();
#         else return ((Object[])object).clone();
#     }
# Frame: the array kind arrives precomputed (one of "int", "long", "short", "byte", "boolean", "char", "float", "double", "object") and the values as an Array; every Java branch clones, so GD duplicates the array. Java clone() is shallow and so is GD duplicate() -- a fresh top-level array sharing element references.
static func source_data_patcher_copy_array_state(kind: String, values: Array) -> Dictionary:
	return {"array": values.duplicate()}

# DataPatcher.FieldData.toString() (N2644, DataPatcher.java:841-846):
#     public String toString(){
#         return "FieldData{" +
#         "type=" + type +
#         ", elementType=" + elementType +
#         ", keyType=" + keyType +
#         '}';
#     }
# Frame: the three Class fields arrive precomputed as their
# simple names (or null); Java concat prints a null Class as
# "null" but GD str(null) is "<null>" (verified headless
# 2026-12-09), so each field gets an explicit null ternary.
# FieldData lives in DataPatcher.java under mod/,
# not io/ -- the draft B11 note.
static func source_field_data_to_string_state(type_name, element_type_name, key_type_name) -> Dictionary:
	return {"to_string": "FieldData{type=" + ("null" if type_name == null else str(type_name)) + ", elementType=" + ("null" if element_type_name == null else str(element_type_name)) + ", keyType=" + ("null" if key_type_name == null else str(key_type_name)) + "}"}
