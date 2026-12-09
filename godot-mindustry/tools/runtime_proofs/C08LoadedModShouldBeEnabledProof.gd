extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- LoadedMod.shouldBeEnabled() (N2620):
	# Mods.java:1310-1312:
	#     public boolean shouldBeEnabled(){
	#         return Core.settings.getBool("mod-" + name + "-enabled", true);
	# Frame (C8-26 SLOT-A10): see the register script DEFERRED for the full frame.
	var stored_true: Dictionary = state.source_loaded_mod_should_be_enabled_state(true, true)
	proof["should_be_enabled_uses_stored_true"] = stored_true.get("should_be_enabled", false) == true
	var stored_false: Dictionary = state.source_loaded_mod_should_be_enabled_state(true, false)
	proof["should_be_enabled_uses_stored_false"] = stored_false.get("should_be_enabled", true) == false
	var absent: Dictionary = state.source_loaded_mod_should_be_enabled_state(false, false)
	proof["should_be_enabled_defaults_true_when_absent"] = absent.get("should_be_enabled", false) == true
	proof["should_be_enabled_returns_one_key_envelope"] = stored_true.size() == 1 and stored_true.has("should_be_enabled")
	proof["should_be_enabled_result_has_key"] = stored_true.has("should_be_enabled")
	var again: Dictionary = state.source_loaded_mod_should_be_enabled_state(true, true)
	proof["should_be_enabled_deterministic"] = again == stored_true
	proof["should_be_enabled_stateless_across_calls"] = state.source_loaded_mod_should_be_enabled_state(false, false) == absent
	proof["should_be_enabled_distinct_inputs_distinct_outputs"] = stored_false.get("should_be_enabled") != stored_true.get("should_be_enabled")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LoadedModShouldBeEnabledProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
