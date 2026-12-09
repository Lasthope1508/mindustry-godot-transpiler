extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Mods.skipModLoading() (N2618):
	# Mods.java:497-499:
	#     public boolean skipModLoading(){
	#         return failedToLaunch && Core.settings.getBool("modcrashdisable", true);
	# Frame (C8-26 SLOT-A8): settings value already resolved (C8-26 SLOT-A8): the frame resolves Core.settings.getBool("modcrashdisable", true) -- default true -- and hands the boolean precomputed; GD applies the &&.
	var both: Dictionary = state.source_mods_skip_mod_loading_state(true, true)
	proof["skip_mod_loading_true_when_failed_and_setting_on"] = both.get("skip_mod_loading", false) == true
	var no_fail: Dictionary = state.source_mods_skip_mod_loading_state(false, true)
	proof["skip_mod_loading_false_when_not_failed"] = no_fail.get("skip_mod_loading", true) == false
	var setting_off: Dictionary = state.source_mods_skip_mod_loading_state(true, false)
	proof["skip_mod_loading_false_when_setting_off"] = setting_off.get("skip_mod_loading", true) == false
	proof["skip_mod_loading_returns_one_key_envelope"] = both.size() == 1 and both.has("skip_mod_loading")
	proof["skip_mod_loading_result_has_skip_mod_loading_key"] = both.has("skip_mod_loading")
	var again: Dictionary = state.source_mods_skip_mod_loading_state(true, true)
	proof["skip_mod_loading_deterministic"] = again == both
	var third: Dictionary = state.source_mods_skip_mod_loading_state(true, true)
	proof["skip_mod_loading_stateless_across_calls"] = third == both
	proof["skip_mod_loading_output_is_bool"] = typeof(both.get("skip_mod_loading")) == TYPE_BOOL
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsSkipModLoadingProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
