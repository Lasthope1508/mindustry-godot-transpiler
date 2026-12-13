extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# ContentParser.fieldOpt(Class<?>, JsonValue) (N2759): value.asString() and the static value precomputed; GD emits getField/get(null) ops and returns null without throwing when the field is missing, exactly like the Java catch-all. A null-valued field also returns null.
	var val: Dictionary = {"token": "sand"}
	var r0: Dictionary = state.source_content_parser_field_opt_state("mindustry.content.Items", "sand", true, val)
	proof["field_opt_value_identity"] = is_same(r0.get("value"), val)
	proof["field_opt_not_throws"] = r0.get("throws") == false
	proof["field_opt_ops_order"] = r0.get("ops") == [["get_field", "mindustry.content.Items", "sand"], ["get", null]]
	var r1: Dictionary = state.source_content_parser_field_opt_state("mindustry.content.Items", "sand", true, null)
	proof["field_opt_null_value_returns_null"] = r1.get("value") == null
	proof["field_opt_null_value_not_throws"] = r1.get("throws") == false
	var r2: Dictionary = state.source_content_parser_field_opt_state("mindustry.content.Items", "nope", false, val)
	proof["field_opt_missing_returns_null"] = r2.get("value") == null
	proof["field_opt_missing_not_throws"] = r2.get("throws") == false
	proof["field_opt_missing_ops_truncated"] = r2.get("ops") == [["get_field", "mindustry.content.Items", "nope"]]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserFieldOptProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
