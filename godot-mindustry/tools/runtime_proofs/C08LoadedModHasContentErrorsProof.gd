extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- LoadedMod.hasContentErrors() (N2620):
	# Mods.java:1318-1320:
	#     public boolean hasContentErrors(){
	#         return !erroredContent.isEmpty();
	# Frame (C8-26 SLOT-A10): see the register script DEFERRED for the full frame.
	var some: Dictionary = state.source_loaded_mod_has_content_errors_state(3)
	proof["has_content_errors_true_when_nonempty"] = some.get("has_content_errors", false) == true
	var one: Dictionary = state.source_loaded_mod_has_content_errors_state(1)
	proof["has_content_errors_true_when_one"] = one.get("has_content_errors", false) == true
	var none: Dictionary = state.source_loaded_mod_has_content_errors_state(0)
	proof["has_content_errors_false_when_empty"] = none.get("has_content_errors", true) == false
	proof["has_content_errors_returns_one_key_envelope"] = some.size() == 1 and some.has("has_content_errors")
	proof["has_content_errors_result_has_key"] = some.has("has_content_errors")
	var again: Dictionary = state.source_loaded_mod_has_content_errors_state(3)
	proof["has_content_errors_deterministic"] = again == some
	proof["has_content_errors_stateless_across_calls"] = state.source_loaded_mod_has_content_errors_state(0) == none
	proof["has_content_errors_distinct_inputs_distinct_outputs"] = none.get("has_content_errors") != some.get("has_content_errors")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LoadedModHasContentErrorsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
