extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var err_mod: Dictionary = {"name": "badmod", "enabled": true, "has_content_errors": true, "errored_content": [{"source_file": "thing", "error": "boom"}], "should_be_enabled": true, "has_unmet_dependencies": false}
	var dis_mod: Dictionary = {"name": "offmod", "enabled": false, "has_content_errors": true, "errored_content": [{"source_file": "other", "error": "zap"}], "should_be_enabled": false, "has_unmet_dependencies": true}
	var dep_mod: Dictionary = {"name": "depmod", "enabled": true, "has_content_errors": false, "errored_content": [], "should_be_enabled": true, "has_unmet_dependencies": true}

	var r0: Dictionary = state.source_mods_check_warnings_state(true, true, [])
	proof["check_warnings_scripts_error_message"] = r0.get("ops") == [["show_error_message", "@mod.scripts.disable"]] and r0.get("scripts_errored_checked") == true
	var r1: Dictionary = state.source_mods_check_warnings_state(false, true, [])
	proof["check_warnings_scripts_null_short_circuit"] = r1.get("ops").is_empty() and r1.get("scripts_errored_checked") == false
	var r2: Dictionary = state.source_mods_check_warnings_state(false, false, [err_mod])
	proof["check_warnings_error_dialog_pane"] = r2.get("error_dialog_shown") == true and r2.get("ops").has(["pane_mod", "badmod"]) and r2.get("ops").has(["add", "@mod.errors"]) and r2.get("ops").has(["button", "@ok", 300, 50])
	var r3: Dictionary = state.source_mods_check_warnings_state(false, false, [dis_mod])
	proof["check_warnings_disabled_mod_not_in_pane"] = r3.get("error_dialog_shown") == true and not r3.get("ops").has(["pane_mod", "offmod"])
	proof["check_warnings_details_button_descriptor"] = r2.get("ops").has(["details_button", "thing", "boom"])
	var r5: Dictionary = state.source_mods_check_warnings_state(false, false, [dep_mod, dis_mod])
	proof["check_warnings_missing_deps_check"] = r5.get("to_check") == ["depmod"] and r5.get("ops").has(["check_dependencies", ["depmod"], false])
	var r6: Dictionary = state.source_mods_check_warnings_state(false, false, [err_mod])
	proof["check_warnings_no_deps_no_check"] = r6.get("to_check").is_empty() and not r6.get("ops").has(["check_dependencies", [], false])
	var hides: int = 0
	for op in r5.get("ops"):
		if op == ["loadfrag_hide"]:
			hides += 1
	proof["check_warnings_loadfrag_hide_twice"] = hides == 2
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsCheckWarningsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
