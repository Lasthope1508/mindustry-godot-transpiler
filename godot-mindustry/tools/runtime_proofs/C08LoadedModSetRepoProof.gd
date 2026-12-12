extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Mods.LoadedMod.setRepo(String) (N2736, core/src/mindustry/mod/Mods.java)
	var r: Dictionary = state.source_loaded_mod_set_repo_state("mymod", "user/repo")
	proof["loaded_mod_set_repo_key"] = r.get("settings_ops")[0].get("key") == "mod-mymod-repo"
	proof["loaded_mod_set_repo_value"] = r.get("settings_ops")[0].get("value") == "user/repo"
	proof["loaded_mod_set_repo_null"] = state.source_loaded_mod_set_repo_state("mymod", null).get("settings_ops")[0].get("value") == null
	proof["loaded_mod_set_repo_empty_name"] = state.source_loaded_mod_set_repo_state("", "x").get("settings_ops")[0].get("key") == "mod--repo"
	proof["loaded_mod_set_repo_op_shape"] = r.get("settings_ops")[0].keys() == ["op", "key", "value"]
	proof["loaded_mod_set_repo_prefix"] = r.get("settings_ops")[0].get("key").begins_with("mod-")
	proof["loaded_mod_set_repo_suffix"] = r.get("settings_ops")[0].get("key").ends_with("-repo")
	proof["loaded_mod_set_repo_single_op"] = r.get("settings_ops").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LoadedModSetRepoProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
