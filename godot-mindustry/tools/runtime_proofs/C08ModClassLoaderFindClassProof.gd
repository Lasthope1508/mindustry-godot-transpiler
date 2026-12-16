extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var cls: Dictionary = {"token": "Cls"}
	var ok_child: Dictionary = {"token": "c1", "load_result": cls, "throws": false}
	var bad_child: Dictionary = {"token": "c0", "throws": true, "error_message": "nope"}
	var r0: Dictionary = state.source_mod_class_loader_find_class_state("com.Foo", false, [ok_child, bad_child])
	proof["find_class_first_child_wins"] = r0.get("throws") == false and is_same(r0.get("result"), cls) and r0.get("ops") == [["set_in_child", true], ["load_class", "c1", "com.Foo"], ["set_in_child", false]]
	var r1: Dictionary = state.source_mod_class_loader_find_class_state("com.Foo", false, [bad_child, ok_child])
	proof["find_class_second_child_after_throw"] = r1.get("throws") == false and r1.get("ops").size() == 6
	var r2: Dictionary = state.source_mod_class_loader_find_class_state("com.Foo", true, [ok_child])
	proof["find_class_in_child_guard"] = r2.get("throws") == true and r2.get("error_message") == "com.Foo" and r2.get("error_token") == null and r2.get("ops") == [["set_in_child", false]]
	var r3: Dictionary = state.source_mod_class_loader_find_class_state("com.Foo", false, [])
	proof["find_class_no_children_fresh_throw"] = r3.get("throws") == true and r3.get("error_message") == "com.Foo" and r3.get("error_token") == null and r3.get("ops").is_empty()
	var bad2: Dictionary = {"token": "c2", "throws": true, "error_message": "second"}
	var r4: Dictionary = state.source_mod_class_loader_find_class_state("com.Foo", false, [bad_child, bad2])
	proof["find_class_last_error_rethrown"] = r4.get("error_message") == "second" and r4.get("error_token") == "c2"
	proof["find_class_finally_resets_flag"] = r0.get("in_child_after") == false and r1.get("in_child_after") == false and r2.get("in_child_after") == false and r4.get("in_child_after") == false
	proof["find_class_result_identity"] = is_same(r1.get("result"), cls)
	proof["find_class_size_snapshot_order"] = r4.get("ops") == [["set_in_child", true], ["load_class", "c0", "com.Foo"], ["set_in_child", false], ["set_in_child", true], ["load_class", "c2", "com.Foo"], ["set_in_child", false]]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModClassLoaderFindClassProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
