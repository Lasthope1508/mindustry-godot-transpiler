extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# ContentParser.field(Class<?>, String) (N2759): field-found and the static value precomputed; GD emits getField/get(null) ops, builds the exact Java IllegalArgumentException message (simpleName + ": not found: '" + name + "'") when the value is null, and passes the precomputed wrapped message through when the field is missing.
	var val: Dictionary = {"token": "lead"}
	var r0: Dictionary = state.source_content_parser_field_state("mindustry.content.Items", "Items", "lead", true, val, null)
	proof["field_value_identity"] = is_same(r0.get("value"), val)
	proof["field_not_throws"] = r0.get("throws") == false and r0.get("error_message") == null
	proof["field_ops_order"] = r0.get("ops") == [["get_field", "mindustry.content.Items", "lead"], ["get", null]]
	var r1: Dictionary = state.source_content_parser_field_state("mindustry.content.Items", "Items", "lead", true, null, null)
	proof["field_null_value_throws"] = r1.get("throws") == true and r1.get("value") == null
	proof["field_null_message_exact"] = r1.get("error_message") == "Items: not found: 'lead'"
	var r2: Dictionary = state.source_content_parser_field_state("mindustry.content.Items", "Items", "nope", false, val, "java.lang.NoSuchFieldException: nope")
	proof["field_missing_throws"] = r2.get("throws") == true and r2.get("value") == null
	proof["field_missing_message_passthrough"] = r2.get("error_message") == "java.lang.NoSuchFieldException: nope"
	proof["field_missing_ops_truncated"] = r2.get("ops") == [["get_field", "mindustry.content.Items", "nope"]]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserFieldProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
