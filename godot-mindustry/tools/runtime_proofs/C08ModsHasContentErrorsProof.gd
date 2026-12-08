extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Mods.hasContentErrors() (N2618):
	# Mods.java:845-847:
	#     public boolean hasContentErrors(){
	#         return mods.contains(LoadedMod::hasContentErrors) || (scripts != null && scripts.hasErrored());
	# Frame (C8-26 SLOT-A8): scripts.hasErrored() is a separate ported method (C8-26 SLOT-A8 / C8-28 A5); the frame hands its boolean precomputed and does not wait for slice order.
	var mod_err: Dictionary = state.source_mods_has_content_errors_state(true, false, false)
	proof["has_content_errors_true_when_mod_errors"] = mod_err.get("has_content_errors", false) == true
	var script_err: Dictionary = state.source_mods_has_content_errors_state(false, true, true)
	proof["has_content_errors_true_when_scripts_errored"] = script_err.get("has_content_errors", false) == true
	var clean: Dictionary = state.source_mods_has_content_errors_state(false, false, false)
	proof["has_content_errors_false_when_clean"] = clean.get("has_content_errors", true) == false
	proof["has_content_errors_returns_one_key_envelope"] = mod_err.size() == 1 and mod_err.has("has_content_errors")
	proof["has_content_errors_result_has_has_content_errors_key"] = mod_err.has("has_content_errors")
	var again: Dictionary = state.source_mods_has_content_errors_state(true, false, false)
	proof["has_content_errors_deterministic"] = again == mod_err
	var third: Dictionary = state.source_mods_has_content_errors_state(true, false, false)
	proof["has_content_errors_stateless_across_calls"] = third == mod_err
	proof["has_content_errors_output_is_bool"] = typeof(mod_err.get("has_content_errors")) == TYPE_BOOL
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsHasContentErrorsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
