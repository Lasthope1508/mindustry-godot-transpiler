extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var cmap: Array = [[{"name": "copper", "mod_present": false, "throws": false, "error": null}], [{"name": "duo", "mod_present": false, "throws": false, "error": null}]]
	var r0: Dictionary = state.source_content_loader_initialize_state("init", true, cmap)
	proof["init_already_returns_early"] = r0.get("ops") == [] and r0.get("added") == false and r0.get("called") == 0
	var r1: Dictionary = state.source_content_loader_initialize_state("init", false, cmap)
	proof["init_iterates_type_order"] = r1.get("ops")[0] == ["callable_get", "copper"] and r1.get("ops")[1] == ["callable_get", "duo"]
	var modmap: Array = [[{"name": "moditem", "mod_present": true, "throws": true, "error": "bad"}, {"name": "lead", "mod_present": false, "throws": false, "error": null}]]
	var r2: Dictionary = state.source_content_loader_initialize_state("init", false, modmap)
	proof["init_mod_error_continues"] = r2.get("throws") == false and r2.get("ops").has(["handle_content_error", "moditem", "bad"]) and r2.get("ops").has(["callable_get", "lead"])
	var vanmap: Array = [[{"name": "copper", "mod_present": false, "throws": true, "error": "bad"}, {"name": "lead", "mod_present": false, "throws": false, "error": null}]]
	var r3: Dictionary = state.source_content_loader_initialize_state("init", false, vanmap)
	proof["init_vanilla_throws_wrapped"] = r3.get("throws") == true and r3.get("error") == "RuntimeException: bad" and not r3.get("ops").has(["callable_get", "lead"])
	proof["init_added_after_complete"] = r1.get("added") == true and r1.get("ops")[2] == ["initialization_add", "init"]
	proof["init_not_added_on_throw"] = r3.get("added") == false and not r3.get("ops").has(["initialization_add", "init"])
	var r4: Dictionary = state.source_content_loader_initialize_state("init", false, [[], []])
	proof["init_empty_map_adds"] = r4.get("added") == true and r4.get("called") == 0
	proof["init_called_count"] = r1.get("called") == 2 and r2.get("called") == 2 and r3.get("called") == 1
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderInitializeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
