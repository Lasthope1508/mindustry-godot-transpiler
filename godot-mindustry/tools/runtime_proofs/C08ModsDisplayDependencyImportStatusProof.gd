extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r_ok: Dictionary = state.source_mods_display_dependency_import_status_state([], ["lib", "core"])
	proof["display_status_success_section"] = r_ok.get("ops").has(["add", "@mod.dependencies.success", "accent"]) and r_ok.get("ops").has(["add", "[accent] > []lib"]) and r_ok.get("ops").has(["add", "[accent] > []core"])
	var r_bad: Dictionary = state.source_mods_display_dependency_import_status_state(["gone"], [])
	proof["display_status_failure_section"] = r_bad.get("ops").has(["add", "@mod.dependencies.failure", "scarlet"]) and r_bad.get("ops").has(["add", "[scarlet] > []gone"]) and not r_bad.get("ops").has(["add", "@mod.dependencies.success", "accent"])
	var r_both: Dictionary = state.source_mods_display_dependency_import_status_state(["gone"], ["lib"])
	var ops: Array = r_both.get("ops")
	proof["display_status_both_sections_order"] = ops.find(["add", "@mod.dependencies.success", "accent"]) < ops.find(["add", "@mod.dependencies.failure", "scarlet"])
	var r_none: Dictionary = state.source_mods_display_dependency_import_status_state([], [])
	proof["display_status_empty_no_sections"] = not r_none.get("ops").has(["add", "@mod.dependencies.success", "accent"]) and not r_none.get("ops").has(["add", "@mod.dependencies.failure", "scarlet"]) and r_none.get("ops").has(["add", "@mod.dependencies.status", "accent"])
	proof["display_status_hidden_handler_success_only"] = r_ok.get("hidden_handler_registered") == true and r_bad.get("hidden_handler_registered") == false and r_none.get("hidden_handler_registered") == false and r_ok.get("ops").has(["hidden_handler", "Exiting to reload mods after dependency auto-import."])
	proof["display_status_reload_exit_text"] = r_ok.get("ops").has(["add", "@mods.reloadexit"]) and not r_bad.get("ops").has(["add", "@mods.reloadexit"])
	proof["display_status_ok_and_close_on_back"] = r_none.get("ops").has(["button", "@ok", 300, 50]) and r_none.get("close_on_back") == true and r_ok.get("close_on_back") == true
	proof["display_status_accent_scarlet_colors"] = r_both.get("ops").has(["image", 300, 2, 4, "accent"]) and r_ok.get("ops").has(["add", "@mod.dependencies.status", "accent"])
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsDisplayDependencyImportStatusProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
