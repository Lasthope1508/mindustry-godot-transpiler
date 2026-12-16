extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var t: Dictionary = {"token": "t"}
	var r0: Dictionary = state.source_content_parser_read_value_state("Block", null, null, t, false, false, true)
	proof["read_value_full_ops"] = r0.get("ops") == [["internal_read", "Block", null, null], ["check_null_fields", t], ["listeners_parsed", "Block", t]] and r0.get("check_null_fields") == true and r0.get("listeners_parsed") == true
	var r1: Dictionary = state.source_content_parser_read_value_state("Block", null, null, null, false, false, true)
	proof["read_value_null_t_skips"] = r1.get("result") == null and r1.get("check_null_fields") == false and r1.get("ops").size() == 1
	var r2: Dictionary = state.source_content_parser_read_value_state("Integer", null, null, t, true, false, true)
	proof["read_value_wrapper_skips"] = r2.get("check_null_fields") == false and r2.get("listeners_parsed") == false
	var r3: Dictionary = state.source_content_parser_read_value_state("int", null, null, t, false, true, true)
	proof["read_value_primitive_skips"] = r3.get("check_null_fields") == false and r3.get("primitive_checked") == true
	var r4: Dictionary = state.source_content_parser_read_value_state(null, "Item", "String", t, false, true, true)
	proof["read_value_null_type_runs"] = r4.get("check_null_fields") == true and r4.get("primitive_checked") == false and r4.get("ops")[0] == ["internal_read", null, "Item", "String"]
	var r5: Dictionary = state.source_content_parser_read_value_state("Block", null, null, t, false, false, false)
	proof["read_value_non_object_no_listeners"] = r5.get("check_null_fields") == true and r5.get("listeners_parsed") == false and r5.get("object_checked") == true
	proof["read_value_short_circuit_flags"] = r1.get("wrapper_checked") == false and r1.get("primitive_checked") == false and r1.get("object_checked") == false and r2.get("primitive_checked") == false and r2.get("object_checked") == false
	proof["read_value_result_identity"] = is_same(r0.get("result"), t)
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserReadValueProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
