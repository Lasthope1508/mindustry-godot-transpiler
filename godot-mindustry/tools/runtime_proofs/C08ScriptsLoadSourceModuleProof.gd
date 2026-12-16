extends Node

const state := preload("res://src/game/SourceScriptsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var validator: Dictionary = {"token": "v"}
	var result: Dictionary = {"token": "ms"}
	var r0: Dictionary = state.source_scripts_load_source_module_state(null, "foo", validator, result)
	proof["load_module_null_mod_returns_null"] = r0.get("result") == null
	proof["load_module_null_mod_no_delegate"] = r0.get("delegate_called") == false and r0.get("ops").is_empty()
	var mod: Dictionary = {"name": "mymod", "root_scripts": "mods/mymod/scripts"}
	var r1: Dictionary = state.source_scripts_load_source_module_state(mod, "foo/bar", validator, result)
	proof["load_module_delegates_with_scripts_root"] = r1.get("delegate_called") == true and r1.get("ops") == [["load_source_delegate", "mymod", "foo/bar", "mods/mymod/scripts", validator]]
	proof["load_module_validator_identity"] = is_same(r1.get("ops")[0][4], validator)
	proof["load_module_result_identity"] = is_same(r1.get("result"), result)
	proof["load_module_id_passed"] = r1.get("ops")[0][2] == "foo/bar"
	proof["load_module_mod_name_passed"] = r1.get("ops")[0][1] == "mymod"
	proof["load_module_ops_order"] = r1.get("ops").size() == 1
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ScriptsLoadSourceModuleProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
