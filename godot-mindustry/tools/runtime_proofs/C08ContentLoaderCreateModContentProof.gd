extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_content_loader_create_mod_content_state(true)
	proof["content_loader_create_mod_content_ops"] = r.get("ops") == [["load_content"]]
	proof["content_loader_create_mod_content_loaded"] = r.get("loaded") == true
	var r2: Dictionary = state.source_content_loader_create_mod_content_state(false)
	proof["content_loader_create_mod_content_null_mods_noop"] = r2.get("ops") == [] and r2.get("loaded") == false
	proof["content_loader_create_mod_content_keys"] = r.keys() == ["ops", "loaded"]
	proof["content_loader_create_mod_content_repeatable"] = state.source_content_loader_create_mod_content_state(true).get("ops") == r.get("ops")
	proof["content_loader_create_mod_content_op_is_array"] = typeof(r.get("ops", [null])[0]) == TYPE_ARRAY
	proof["content_loader_create_mod_content_single_op"] = r.get("ops", []).size() == 1
	proof["content_loader_create_mod_content_op_name"] = r.get("ops", [[]])[0][0] == "load_content"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderCreateModContentProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
