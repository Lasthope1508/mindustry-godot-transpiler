extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- LoadedMod.enabled() (N2620):
	# Mods.java:1306-1308:
	#     public boolean enabled(){
	#         return state == ModState.enabled || state == ModState.contentErrors;
	# Frame (C8-26 SLOT-A10): see the register script DEFERRED for the full frame.
	var on: Dictionary = state.source_loaded_mod_enabled_state("enabled")
	proof["enabled_true_enabled"] = on.get("enabled", false) == true
	var errors: Dictionary = state.source_loaded_mod_enabled_state("contentErrors")
	proof["enabled_true_content_errors"] = errors.get("enabled", false) == true
	var off: Dictionary = state.source_loaded_mod_enabled_state("disabled")
	proof["enabled_false_disabled"] = off.get("enabled", true) == false
	var missing: Dictionary = state.source_loaded_mod_enabled_state("missing")
	proof["enabled_false_other_state"] = missing.get("enabled", true) == false
	proof["enabled_returns_one_key_envelope"] = on.size() == 1 and on.has("enabled")
	proof["enabled_result_has_enabled_key"] = on.has("enabled")
	var again: Dictionary = state.source_loaded_mod_enabled_state("enabled")
	proof["enabled_deterministic"] = again == on
	proof["enabled_distinct_inputs_distinct_outputs"] = off.get("enabled") != on.get("enabled")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LoadedModEnabledProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
