extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r0: Dictionary = state.source_content_parser_check_null_fields_state({"is_null": true})
	proof["check_null_fields_null_guard"] = not r0.get("throws") and r0.get("checked").is_empty()
	var r1: Dictionary = state.source_content_parser_check_null_fields_state({"class_name": "arc.graphics.Color", "fields": [{"name": "r", "value_null": true, "type_name": "Object"}]})
	proof["check_null_fields_arc_guard"] = not r1.get("throws") and r1.get("checked").is_empty()
	var r2: Dictionary = state.source_content_parser_check_null_fields_state({"class_name": "mindustry.type.Item", "simple_name": "Item", "object_string": "item", "fields": [{"name": "cost", "primitive": true, "value_null": true, "type_name": "float"}]})
	proof["check_null_fields_primitive_skip"] = not r2.get("throws") and r2.get("checked") == ["cost"]
	var r3: Dictionary = state.source_content_parser_check_null_fields_state({"class_name": "mindustry.type.Item", "simple_name": "Item", "object_string": "item", "fields": [{"name": "icon", "nullable": true, "value_null": true, "type_name": "TextureRegion"}]})
	proof["check_null_fields_nullable_skip"] = not r3.get("throws")
	var r4: Dictionary = state.source_content_parser_check_null_fields_state({"class_name": "mindustry.type.Item", "simple_name": "Item", "object_string": "item", "fields": [{"name": "icons", "value_null": true, "type_name": "TextureRegion[][]"}]})
	proof["check_null_fields_implicit_nullable"] = not r4.get("throws")
	var r5: Dictionary = state.source_content_parser_check_null_fields_state({"class_name": "mindustry.type.Item", "simple_name": "Item", "object_string": "item", "fields": [{"name": "name", "value_null": true, "type_name": "String"}]})
	proof["check_null_fields_missing_throws"] = r5.get("throws") and r5.get("error_message") == "java.lang.RuntimeException: 'name' in Item is missing! item.name cannot be null."
	var r6: Dictionary = state.source_content_parser_check_null_fields_state({"class_name": "mindustry.type.Item$1", "simple_name": "", "super_simple_name": "Item", "is_anonymous": true, "object_string": "item", "fields": [{"name": "name", "value_null": true, "type_name": "String"}]})
	proof["check_null_fields_anonymous_super"] = r6.get("throws") and r6.get("error_message").contains("in Item is missing!")
	var r7: Dictionary = state.source_content_parser_check_null_fields_state({"class_name": "mindustry.type.Item", "simple_name": "Item", "object_string": "item", "fields": [{"name": "name", "get_throws": true, "error_message": "IllegalAccessException"}]})
	proof["check_null_fields_get_throws_wrapped"] = r7.get("throws") and r7.get("error_message") == "java.lang.RuntimeException: IllegalAccessException"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserCheckNullFieldsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
