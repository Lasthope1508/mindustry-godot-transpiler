extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# Mods.contextRun(LoadedMod, Runnable) (N2754): run outcome is a precomputed flag; GD builds the exact "Error loading mod " + meta.name wrap message only on throw.
	var r0: Dictionary = state.source_mods_context_run_state("alpha", false)
	proof["context_run_success_no_throw"] = r0.get("throws") == false
	proof["context_run_success_message_null"] = r0.get("message") == null
	var r1: Dictionary = state.source_mods_context_run_state("alpha", true)
	proof["context_run_throw_wrapped"] = r1.get("throws") == true
	proof["context_run_message_exact"] = r1.get("message") == "Error loading mod alpha"
	proof["context_run_message_uses_meta_name"] = state.source_mods_context_run_state("beta-mod", true).get("message") == "Error loading mod beta-mod"
	proof["context_run_empty_meta_name"] = state.source_mods_context_run_state("", true).get("message") == "Error loading mod "
	proof["context_run_throw_flag_only"] = r1.get("throws") == true and r0.get("throws") == false
	proof["context_run_repeat_same"] = state.source_mods_context_run_state("alpha", true) == r1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsContextRunProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
