extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- LoadedMod.hasUnmetDependencies() (N2620):
	# Mods.java:1314-1316:
	#     public boolean hasUnmetDependencies(){
	#         return !missingDependencies.isEmpty();
	# Frame (C8-26 SLOT-A10): see the register script DEFERRED for the full frame.
	var some: Dictionary = state.source_loaded_mod_has_unmet_dependencies_state(2)
	proof["has_unmet_dependencies_true_when_nonempty"] = some.get("has_unmet_dependencies", false) == true
	var one: Dictionary = state.source_loaded_mod_has_unmet_dependencies_state(1)
	proof["has_unmet_dependencies_true_when_one"] = one.get("has_unmet_dependencies", false) == true
	var none: Dictionary = state.source_loaded_mod_has_unmet_dependencies_state(0)
	proof["has_unmet_dependencies_false_when_empty"] = none.get("has_unmet_dependencies", true) == false
	proof["has_unmet_dependencies_returns_one_key_envelope"] = some.size() == 1 and some.has("has_unmet_dependencies")
	proof["has_unmet_dependencies_result_has_key"] = some.has("has_unmet_dependencies")
	var again: Dictionary = state.source_loaded_mod_has_unmet_dependencies_state(2)
	proof["has_unmet_dependencies_deterministic"] = again == some
	proof["has_unmet_dependencies_stateless_across_calls"] = state.source_loaded_mod_has_unmet_dependencies_state(0) == none
	proof["has_unmet_dependencies_distinct_inputs_distinct_outputs"] = none.get("has_unmet_dependencies") != some.get("has_unmet_dependencies")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LoadedModHasUnmetDependenciesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
