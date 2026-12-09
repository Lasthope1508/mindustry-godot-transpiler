extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Mods.hasScripts() (N2618):
	# Mods.java:488-490:
	#     public boolean hasScripts(){
	#         return scripts != null;
	# Frame (C8-26 SLOT-A8): null-check (C8-26 SLOT-A8): the frame hands the scripts-present flag precomputed; GD applies the same boolean passthrough.
	var present: Dictionary = state.source_mods_has_scripts_state(true)
	proof["has_scripts_true_when_present"] = present.get("has_scripts", false) == true
	var absent: Dictionary = state.source_mods_has_scripts_state(false)
	proof["has_scripts_false_when_absent"] = absent.get("has_scripts", true) == false
	proof["has_scripts_returns_one_key_envelope"] = present.size() == 1 and present.has("has_scripts")
	proof["has_scripts_result_has_has_scripts_key"] = present.has("has_scripts")
	var again: Dictionary = state.source_mods_has_scripts_state(true)
	proof["has_scripts_deterministic"] = again == present
	var third: Dictionary = state.source_mods_has_scripts_state(true)
	proof["has_scripts_stateless_across_calls"] = third == present
	proof["has_scripts_output_is_bool"] = typeof(present.get("has_scripts")) == TYPE_BOOL
	proof["has_scripts_true_and_false_differ"] = present.get("has_scripts") != absent.get("has_scripts")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsHasScriptsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
