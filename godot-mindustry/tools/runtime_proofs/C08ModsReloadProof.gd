extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# Mods.reload() (N2754): new_imports descriptors carry the post-updateDependencies dependency lists; GD emits one update op per import, removes imports with both lists empty, then either checks dependencies (hasSoft computed over the remaining imports only) or emits the reload-exit info op.
	var r0: Dictionary = state.source_mods_reload_state([{"name": "a", "missing_dependencies": [], "soft_dependencies": []}])
	proof["reload_all_satisfied_exits"] = r0.get("check_dependencies") == false and r0.get("remaining") == []
	var r1: Dictionary = state.source_mods_reload_state([{"name": "a", "missing_dependencies": ["x"], "soft_dependencies": []}])
	proof["reload_missing_checks"] = r1.get("check_dependencies") == true and r1.get("remaining") == ["a"]
	var r2: Dictionary = state.source_mods_reload_state([{"name": "a", "missing_dependencies": [], "soft_dependencies": ["y"]}])
	proof["reload_soft_only_kept"] = r2.get("remaining") == ["a"] and r2.get("check_dependencies") == true
	var r3: Dictionary = state.source_mods_reload_state([{"name": "a", "missing_dependencies": [], "soft_dependencies": []}, {"name": "b", "missing_dependencies": ["x"], "soft_dependencies": []}])
	proof["reload_has_soft_over_remaining"] = r3.get("ops").has(["check_dependencies", ["b"], false])
	var r4: Dictionary = state.source_mods_reload_state([{"name": "a", "missing_dependencies": ["x"], "soft_dependencies": ["y"]}, {"name": "b", "missing_dependencies": [], "soft_dependencies": []}])
	proof["reload_update_ops_per_import"] = r4.get("ops")[0] == ["update_dependencies", "a"] and r4.get("ops")[1] == ["update_dependencies", "b"]
	proof["reload_empty_imports_exits"] = state.source_mods_reload_state([]).get("check_dependencies") == false
	proof["reload_remaining_names_order"] = r4.get("remaining") == ["a"]
	proof["reload_exit_message_exact"] = r0.get("ops").has(["show_info_on_hidden", "@mods.reloadexit", "Exiting to reload mods."])

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsReloadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
