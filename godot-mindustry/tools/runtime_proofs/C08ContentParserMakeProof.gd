extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# ContentParser.make(Class<T>, String) (N2759): type_name plus constructor-found/instance precomputed; GD emits getDeclaredConstructor(String.class), setAccessible(true) and newInstance(name) descriptor ops in Java order, truncated at the throw point, name and instance identity passthrough. The make(Class<T>) overload at 1185 is NOT in this slot.
	var inst: Dictionary = {"token": "made"}
	var name_token: Array = ["mod-name"]
	var r0: Dictionary = state.source_content_parser_make_state("Item", name_token, true, inst, false)
	proof["make_instance_identity"] = is_same(r0.get("instance"), inst) and r0.get("throws") == false
	proof["make_ops_order"] = r0.get("ops") == [["get_declared_constructor", "Item", "String"], ["set_accessible", true], ["new_instance", name_token]]
	proof["make_name_identity"] = is_same(r0.get("ops")[2][1], name_token)
	proof["make_null_name_allowed"] = state.source_content_parser_make_state("Item", null, true, inst, false).get("ops")[2] == ["new_instance", null]
	var r1: Dictionary = state.source_content_parser_make_state("Item", "x", false, inst, false)
	proof["make_missing_constructor_throws"] = r1.get("throws") == true and r1.get("instance") == null
	proof["make_missing_constructor_ops_truncated"] = r1.get("ops") == [["get_declared_constructor", "Item", "String"]]
	var r2: Dictionary = state.source_content_parser_make_state("Item", "x", true, inst, true)
	proof["make_instance_throws_wrapped"] = r2.get("throws") == true and r2.get("instance") == null
	proof["make_instance_throws_ops_complete"] = r2.get("ops").size() == 3
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserMakeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
