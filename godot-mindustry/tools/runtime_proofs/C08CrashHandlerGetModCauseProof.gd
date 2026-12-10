extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- CrashHandler.getModCause(Throwable) (N2661):
	# CrashHandler.java:120-137. Frame: mods_present plus the
	# precomputed stack-trace entries and the mod list in
	# mods.list() order; GD returns the matching mod NAME.
	var mods: Array = [
		{"name": "example-mod", "main": "com.example.mod"},
		{"name": "other-mod", "main": "org.other"},
	]
	var trace: Array = [
		{"class_name": "com.example.mod.MyClass", "file_name": "MyClass.java"},
	]
	var result: Dictionary = state.source_crash_handler_get_mod_cause_state(true, trace, mods)
	proof["get_mod_cause_returns_matching_mod"] = result.get("mod") == "example-mod"
	var no_mods: Dictionary = state.source_crash_handler_get_mod_cause_state(false, trace, mods)
	proof["get_mod_cause_returns_null_when_no_mods"] = no_mods.has("mod") and no_mods.get("mod") == null
	var system_trace: Array = [
		{"class_name": "mindustry.core.Version", "file_name": "Version.java"},
		{"class_name": "com.example.mod.MyClass", "file_name": "MyClass.java"},
	]
	var system_result: Dictionary = state.source_crash_handler_get_mod_cause_state(true, system_trace, mods)
	proof["get_mod_cause_skips_system_classes"] = system_result.get("mod") == "example-mod"
	var js_trace: Array = [
		{"class_name": "some.foreign.Class", "file_name": "example-mod/main.js"},
	]
	var js_mods: Array = [
		{"name": "example-mod", "main": null},
	]
	var js_result: Dictionary = state.source_crash_handler_get_mod_cause_state(true, js_trace, js_mods)
	proof["get_mod_cause_js_file_match"] = js_result.get("mod") == "example-mod"
	var foreign_trace: Array = [
		{"class_name": "some.foreign.Class", "file_name": "Other.java"},
	]
	var no_match: Dictionary = state.source_crash_handler_get_mod_cause_state(true, foreign_trace, mods)
	proof["get_mod_cause_returns_null_when_no_match"] = no_match.has("mod") and no_match.get("mod") == null
	var two_mods: Array = [
		{"name": "first-mod", "main": "some.foreign"},
		{"name": "second-mod", "main": "some.foreign"},
	]
	var first_result: Dictionary = state.source_crash_handler_get_mod_cause_state(true, foreign_trace, two_mods)
	proof["get_mod_cause_returns_first_matching_mod"] = first_result.get("mod") == "first-mod"
	proof["get_mod_cause_envelope_keys_exact"] = result.keys() == ["mod"]
	var again: Dictionary = state.source_crash_handler_get_mod_cause_state(true, trace, mods)
	proof["get_mod_cause_deterministic"] = again == result
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08CrashHandlerGetModCauseProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
