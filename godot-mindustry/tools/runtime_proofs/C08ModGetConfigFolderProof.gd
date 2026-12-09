extends Node

const mods_state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Mod.getConfigFolder() (N2631):
# Mod.getConfigFolder() (core/src/mindustry/mod/Mod.java):
#     public Fi getConfigFolder(){
#         return Vars.mods.getConfigFolder(this);
# Delegate into Vars.mods.getConfigFolder(this); Fi is a path String in the frame.

	proof["mod_get_config_folder_passthrough"] = mods_state.source_mod_get_config_folder_state("mods/my-mod").get("config_folder") == "mods/my-mod"
	proof["mod_get_config_folder_empty"] = mods_state.source_mod_get_config_folder_state("").get("config_folder") == ""
	proof["mod_get_config_folder_nested"] = mods_state.source_mod_get_config_folder_state("mods/a/b").get("config_folder") == "mods/a/b"
	proof["mod_get_config_folder_trailing_slash"] = mods_state.source_mod_get_config_folder_state("mods/x/").get("config_folder") == "mods/x/"
	proof["mod_get_config_folder_with_spaces"] = mods_state.source_mod_get_config_folder_state("mods/my mod").get("config_folder") == "mods/my mod"
	var result: Dictionary = mods_state.source_mod_get_config_folder_state("mods/my-mod")
	proof["mod_get_config_folder_returns_string"] = typeof(result.get("config_folder")) == TYPE_STRING
	proof["mod_get_config_folder_result_has_key"] = result.has("config_folder")
	proof["mod_get_config_folder_result_size_one"] = result.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModGetConfigFolderProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
