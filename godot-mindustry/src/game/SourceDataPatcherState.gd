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
