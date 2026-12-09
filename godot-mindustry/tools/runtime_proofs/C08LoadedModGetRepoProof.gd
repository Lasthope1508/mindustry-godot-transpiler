extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- LoadedMod.getRepo() (N2620):
	# Mods.java:1298-1300:
	#     public String getRepo(){
	#         return Core.settings.getString("mod-" + name + "-repo", meta.repo);
	# Frame (C8-26 SLOT-A10): see the register script DEFERRED for the full frame.
	var stored: Dictionary = state.source_loaded_mod_get_repo_state(true, "https://example.com/repo", "fallback-repo")
	proof["get_repo_uses_stored_when_present"] = stored.get("repo", "") == "https://example.com/repo"
	var fallback: Dictionary = state.source_loaded_mod_get_repo_state(false, "https://example.com/repo", "fallback-repo")
	proof["get_repo_falls_back_to_meta_repo"] = fallback.get("repo", "") == "fallback-repo"
	var fallback_null: Dictionary = state.source_loaded_mod_get_repo_state(false, "https://example.com/repo", null)
	proof["get_repo_falls_back_null_meta_repo"] = fallback_null.get("repo", "sentinel") == null
	proof["get_repo_returns_one_key_envelope"] = stored.size() == 1 and stored.has("repo")
	proof["get_repo_result_has_repo_key"] = stored.has("repo")
	var again: Dictionary = state.source_loaded_mod_get_repo_state(true, "https://example.com/repo", "fallback-repo")
	proof["get_repo_deterministic"] = again == stored
	proof["get_repo_stateless_across_calls"] = state.source_loaded_mod_get_repo_state(false, "x", "fallback-repo") == fallback
	proof["get_repo_distinct_inputs_distinct_outputs"] = stored.get("repo") != fallback.get("repo")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LoadedModGetRepoProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
