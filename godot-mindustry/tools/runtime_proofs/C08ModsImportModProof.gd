extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0: Dictionary = state.source_mods_import_mod_state("primary:Example Java", [], null, null, "example")
	proof["import_name_sanitized"] = r0.get("final_name") == "primary_Example_Java" and r0.get("dest_name") == "primary_Example_Java.zip"
	var r1: Dictionary = state.source_mods_import_mod_state("mod", ["mod.zip", "mod1.zip"], null, null, "mod")
	proof["import_conflict_count_suffix"] = r1.get("final_name") == "mod2" and r1.get("dest_name") == "mod2.zip"
	proof["import_ops_order"] = r0.get("ops").slice(0, 3) == [["copy_to", "primary_Example_Java.zip"], ["load_mod", "primary_Example_Java.zip", true, true], ["mods_add", "example"]] and r0.get("ops")[-1] == ["fire", "importMod"]
	proof["import_settings_enabled_key"] = ["settings_put", "mod-example-enabled", true] in r0.get("ops") and ["post_load_icon", "example"] in r0.get("ops")
	var r2: Dictionary = state.source_mods_import_mod_state("mod", [], {"kind": "io", "message": "disk"}, null, "mod")
	proof["import_copy_io_rethrows_deletes"] = r2.get("error") == {"type": "IOException", "message": "disk"} and r2.get("ops") == [["copy_to", "mod.zip"], ["delete", "mod.zip"]] and r2.get("loaded") == null
	var r3: Dictionary = state.source_mods_import_mod_state("mod", [], null, {"kind": "other", "class_name": "RuntimeException", "message": "bad meta"}, "mod")
	proof["import_load_other_wraps_io"] = r3.get("error") == {"type": "IOException", "cause_class": "RuntimeException", "cause_message": "bad meta"} and ["delete", "mod.zip"] in r3.get("ops")
	var r4: Dictionary = state.source_mods_import_mod_state("mod", [], null, {"kind": "io", "message": "zip"}, "mod")
	proof["import_load_io_rethrows"] = r4.get("error") == {"type": "IOException", "message": "zip"} and not r4.get("error").has("cause_class")
	proof["import_requires_reload_only_success"] = r0.get("requires_reload") == true and r2.get("requires_reload") == false and r3.get("requires_reload") == false
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsImportModProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
