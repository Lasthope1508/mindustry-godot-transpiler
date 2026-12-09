extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Mods.requiresReload() (N2618):
	# Mods.java:492-494:
	#     public boolean requiresReload(){
	#         return requiresReload;
	# Frame (C8-26 SLOT-A8): field passthrough (C8-26 SLOT-A8): the frame hands the requiresReload field precomputed; GD returns it unchanged.
	var set: Dictionary = state.source_mods_requires_reload_state(true)
	proof["requires_reload_true_when_set"] = set.get("requires_reload", false) == true
	var clear: Dictionary = state.source_mods_requires_reload_state(false)
	proof["requires_reload_false_when_clear"] = clear.get("requires_reload", true) == false
	proof["requires_reload_returns_one_key_envelope"] = set.size() == 1 and set.has("requires_reload")
	proof["requires_reload_result_has_requires_reload_key"] = set.has("requires_reload")
	var again: Dictionary = state.source_mods_requires_reload_state(true)
	proof["requires_reload_deterministic"] = again == set
	var third: Dictionary = state.source_mods_requires_reload_state(true)
	proof["requires_reload_stateless_across_calls"] = third == set
	proof["requires_reload_output_is_bool"] = typeof(set.get("requires_reload")) == TYPE_BOOL
	proof["requires_reload_true_and_false_differ"] = set.get("requires_reload") != clear.get("requires_reload")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsRequiresReloadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
