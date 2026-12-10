extends Node

const state := preload("res://src/game/SourceDataPatcherState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- DataPatcher.resolve(Object, String, FieldData) (N2666):
	# mod/DataPatcher.java:
	# Object[] resolve(Object object, String field, @Nullable FieldData metadata) throws Exception{
	# if(object == null) return null;
	# if(object == root){
	# ContentType ctype = nameToType.get(field);
	# if(ctype == null){
	# warn("Invalid content type: " + field);
	# return null;
	# }
	# return new Object[]{Vars.content.getNamesBy(ctype), new FieldData(ObjectMap.class, MappableContent.class, String.class)};
	# }else if(object instanceof Seq<?> || object.getClass().isArray()){
	# int i = Strings.parseInt(field);
	# int length = object instanceof Seq s ? s.size : Array.getLength(object);
	# if(i == Integer.MIN_VALUE){
	# warn("Invalid number for array access: '@'", field);
	# return null;
	# }else if(i < 0 || i >= length){
	# warn("Number outside of array bounds: '" + field + "' (length is " + length + ")");
	# return null;
	# }
	# Object prev = object instanceof Seq s ? s.get(i) : Array.get(object, i);
	# reset(() -> {
	# if(object instanceof Seq seq){
	# seq.set(i, prev);
	# }else{
	# Array.set(object, i, prev);
	# }
	# });
	# return new Object[]{prev, metadata != null ? new FieldData(object instanceof Seq<?> ? metadata.elementType : metadata.type.getComponentType(), null, null) : null};
	# }else if(object instanceof ObjectMap map){
	# Object key = convertKeyType(field, metadata.keyType);
	# if(key == null){
	# warn("Null key: '@'", field);
	# return null;
	# }
	# Object mapValue = map.get(key);
	# if(mapValue == null){
	# warn("No key found: '@'", field);
	# return null;
	# }
	# return new Object[]{mapValue, null};
	# }else{
	# Class<?> actualType = object.getClass();
	# if(actualType.isAnonymousClass()) actualType = actualType.getSuperclass();
	# var fields = parser.getJson().getFields(actualType);
	# var fdata = fields.get(field);
	# if(fdata != null){
	# if(checkField(fdata.field)) return null;
	# return new Object[]{fdata.field.get(object), new FieldData(fdata)};
	# }else{
	# warn("Unknown field: '@' for '@'", field, actualType.getName());
	# return null;
	# }
	# }
	# }
	# Vectors cross-checked against an independent Python
	# implementation of the same Java algorithm (2026-12-10).

	# Null object: returns null, no warnings, no reset.
	var null_object: Dictionary = state.source_data_patcher_resolve_state("x", "null", null, [], 0, 0, null, false, null, null, null, null, false, "")
	proof["resolve_null_object"] = null_object.get("result") == null and null_object.get("warnings", ["?"]) == [] and null_object.get("reset") == null

	# Root + valid content type: names + ObjectMap FieldData.
	var root_valid: Dictionary = state.source_data_patcher_resolve_state("item", "root", "item", ["copper", "lead"], 0, 0, null, false, null, null, null, null, false, "")
	var root_valid_result: Array = root_valid.get("result", [])
	proof["resolve_root_valid_type"] = root_valid_result.size() == 2 and root_valid_result[0] == ["copper", "lead"] and root_valid_result[1] == {"type_name": "ObjectMap", "element_type_name": "MappableContent", "key_type_name": "String"} and root_valid.get("warnings", ["?"]) == []

	# Root + unknown content type: null + warning.
	var root_invalid: Dictionary = state.source_data_patcher_resolve_state("nope", "root", null, [], 0, 0, null, false, null, null, null, null, false, "")
	proof["resolve_root_invalid_type"] = root_invalid.get("result") == null and root_invalid.get("warnings", []) == ["Invalid content type: nope"]

	# Seq + valid index: prev value + element FieldData + reset descriptor.
	var seq_valid: Dictionary = state.source_data_patcher_resolve_state("1", "seq", null, [], 1, 3, "B", true, {"type_name": "String", "element_type_name": null, "key_type_name": null}, null, null, null, false, "")
	var seq_valid_result: Array = seq_valid.get("result", [])
	proof["resolve_seq_valid_index"] = seq_valid_result.size() == 2 and seq_valid_result[0] == "B" and seq_valid_result[1] == {"type_name": "String", "element_type_name": null, "key_type_name": null} and seq_valid.get("reset") == {"index": 1, "prev_value": "B", "is_seq": true} and seq_valid.get("warnings", ["?"]) == []

	# Seq + unparseable field: Integer.MIN_VALUE sentinel -> warning.
	var seq_bad_number: Dictionary = state.source_data_patcher_resolve_state("abc", "seq", null, [], -2147483648, 3, null, true, null, null, null, null, false, "")
	proof["resolve_seq_invalid_number"] = seq_bad_number.get("result") == null and seq_bad_number.get("warnings", []) == ["Invalid number for array access: 'abc'"] and seq_bad_number.get("reset") == null

	# Seq + index outside bounds: warning carries the length.
	var seq_out: Dictionary = state.source_data_patcher_resolve_state("5", "seq", null, [], 5, 3, null, true, null, null, null, null, false, "")
	proof["resolve_seq_out_of_bounds"] = seq_out.get("result") == null and seq_out.get("warnings", []) == ["Number outside of array bounds: '5' (length is 3)"]

	# ObjectMap legs: hit returns [value, null]; missing key warns;
	# null converted key warns. One key, three calls.
	var map_hit: Dictionary = state.source_data_patcher_resolve_state("key1", "map", null, [], 0, 0, null, false, null, "key1", 42, null, false, "")
	var map_hit_result: Array = map_hit.get("result", [])
	var map_missing: Dictionary = state.source_data_patcher_resolve_state("key2", "map", null, [], 0, 0, null, false, null, "key2", null, null, false, "")
	var map_null_key: Dictionary = state.source_data_patcher_resolve_state("key3", "map", null, [], 0, 0, null, false, null, null, null, null, false, "")
	proof["resolve_map_legs"] = map_hit_result.size() == 2 and map_hit_result[0] == 42 and map_hit_result[1] == null and map_hit.get("warnings", ["?"]) == [] and map_missing.get("result") == null and map_missing.get("warnings", []) == ["No key found: 'key2'"] and map_null_key.get("result") == null and map_null_key.get("warnings", []) == ["Null key: 'key3'"]

	# Reflection legs: field hit returns [value, FieldData];
	# unknown field warns with the type name; @NoPatch
	# (checkField true) returns null with its warning.
	# One key, three calls.
	var field_hit: Dictionary = state.source_data_patcher_resolve_state("speed", "object", null, [], 0, 0, null, false, null, null, null, {"field_value": 7, "type_name": "int", "element_type_name": null, "key_type_name": null}, false, "mindustry.SomeClass")
	var field_hit_result: Array = field_hit.get("result", [])
	var field_unknown: Dictionary = state.source_data_patcher_resolve_state("zzz", "object", null, [], 0, 0, null, false, null, null, null, null, false, "mindustry.SomeClass")
	var field_blocked: Dictionary = state.source_data_patcher_resolve_state("speed", "object", null, [], 0, 0, null, false, null, null, null, {"field_value": 7, "type_name": "int", "element_type_name": null, "key_type_name": null}, true, "mindustry.SomeClass")
	proof["resolve_field_legs"] = field_hit_result.size() == 2 and field_hit_result[0] == 7 and field_hit_result[1] == {"type_name": "int", "element_type_name": null, "key_type_name": null} and field_hit.get("warnings", ["?"]) == [] and field_unknown.get("result") == null and field_unknown.get("warnings", []) == ["Unknown field: 'zzz' for 'mindustry.SomeClass'"] and field_blocked.get("result") == null and field_blocked.get("warnings", []) == ["Field 'speed' cannot be edited."]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataPatcherResolveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
