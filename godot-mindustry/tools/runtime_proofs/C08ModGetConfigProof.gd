extends Node

const mods_state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Mod.getConfig() (N2631):
# Mod.getConfig() (core/src/mindustry/mod/Mod.java):
#     public Fi getConfig(){
#         return Vars.mods.getConfig(this);
# Delegate into Vars.mods.getConfig(this); Fi is a path String in the frame.

	proof["mod_get_config_passthrough"] = mods_state.source_mod_get_config_state("mods/my-mod/config.json").get("config") == "mods/my-mod/config.json"
	proof["mod_get_config_empty"] = mods_state.source_mod_get_config_state("").get("config") == ""
	proof["mod_get_config_nested"] = mods_state.source_mod_get_config_state("mods/a/b/config.json").get("config") == "mods/a/b/config.json"
	proof["mod_get_config_trailing_slash"] = mods_state.source_mod_get_config_state("mods/x/").get("config") == "mods/x/"
	proof["mod_get_config_with_spaces"] = mods_state.source_mod_get_config_state("mods/my mod/config.json").get("config") == "mods/my mod/config.json"
	var result: Dictionary = mods_state.source_mod_get_config_state("mods/my-mod/config.json")
	proof["mod_get_config_returns_string"] = typeof(result.get("config")) == TYPE_STRING
	proof["mod_get_config_result_has_key"] = result.has("config")
	proof["mod_get_config_result_size_one"] = result.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModGetConfigProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
