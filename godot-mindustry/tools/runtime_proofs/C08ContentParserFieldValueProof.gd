extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# ContentParser.field(Class<?>, JsonValue) (N2759): value.asString() arrives precomputed as name; GD delegates to the field(Class, String) sibling of this same slot and returns its result verbatim.
	var val: Dictionary = {"token": "copper"}
	var r0: Dictionary = state.source_content_parser_field_value_state("mindustry.content.Items", "Items", "copper", true, val, null)
	proof["field_value_identity"] = is_same(r0.get("value"), val)
	proof["field_value_not_throws"] = r0.get("throws") == false and r0.get("error_message") == null
	proof["field_value_ops"] = r0.get("ops") == [["get_field", "mindustry.content.Items", "copper"], ["get", null]]
	var r1: Dictionary = state.source_content_parser_field_value_state("mindustry.content.Items", "Items", "copper", true, null, null)
	proof["field_value_null_throws"] = r1.get("throws") == true and r1.get("value") == null
	proof["field_value_null_message"] = r1.get("error_message") == "Items: not found: 'copper'"
	var r2: Dictionary = state.source_content_parser_field_value_state("mindustry.content.Items", "Items", "nope", false, val, "java.lang.NoSuchFieldException: nope")
	proof["field_value_missing_throws"] = r2.get("throws") == true and r2.get("value") == null
	proof["field_value_missing_message_passthrough"] = r2.get("error_message") == "java.lang.NoSuchFieldException: nope"
	proof["field_value_missing_ops_truncated"] = r2.get("ops") == [["get_field", "mindustry.content.Items", "nope"]]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserFieldValueProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
