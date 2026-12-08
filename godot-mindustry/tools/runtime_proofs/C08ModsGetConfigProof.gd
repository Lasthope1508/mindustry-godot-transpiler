extends Node

const mods_state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Mods.getConfig(Mod) (N2631):
# Mods.getConfig(Mod) (core/src/mindustry/mod/Mods.java):
#     public Fi getConfig(Mod mod){
#         return getConfigFolder(mod).child("config.json");
# getConfigFolder(mod) is resolved by the frame (see Mods.java:64-69); GD only appends "/config.json".

	proof["mods_get_config_joins_json"] = mods_state.source_mods_get_config_state("mods/my-mod").get("config") == "mods/my-mod/config.json"
	proof["mods_get_config_empty_folder"] = mods_state.source_mods_get_config_state("").get("config") == "/config.json"
	proof["mods_get_config_nested_folder"] = mods_state.source_mods_get_config_state("mods/a/b").get("config") == "mods/a/b/config.json"
	proof["mods_get_config_suffix_is_json"] = mods_state.source_mods_get_config_state("mods/x").get("config").ends_with("config.json")
	proof["mods_get_config_starts_with_folder"] = mods_state.source_mods_get_config_state("mods/x").get("config").begins_with("mods/x")
	var result: Dictionary = mods_state.source_mods_get_config_state("mods/my-mod")
	proof["mods_get_config_returns_string"] = typeof(result.get("config")) == TYPE_STRING
	proof["mods_get_config_result_has_key"] = result.has("config")
	proof["mods_get_config_result_size_one"] = result.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsGetConfigProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
