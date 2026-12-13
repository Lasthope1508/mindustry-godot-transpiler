extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# Mods.getConfigFolder(Mod) (N2754): load_name is the metas.get(mod.getClass()) result name precomputed (null when absent); GD throws the exact IllegalArgumentException message, else builds modDirectory + "/" + load.name and emits the mkdirs op. Mods.getConfig (already ported) delegates here in Java; its exact_exprs are not re-quoted.
	var r0: Dictionary = state.source_mods_get_config_folder_state("mymod", "/data/mods")
	proof["config_folder_path_built"] = r0.get("folder") == "/data/mods/mymod"
	proof["config_folder_mkdir_op"] = r0.get("ops") == [["mkdirs", "/data/mods/mymod"]]
	var r1: Dictionary = state.source_mods_get_config_folder_state(null, "/data/mods")
	proof["config_folder_null_load_throws"] = r1.get("throws") == true and r1.get("folder") == null
	proof["config_folder_throw_message_exact"] = r1.get("message") == "Mod is not loaded yet (or missing)!"
	proof["config_folder_throw_no_ops"] = r1.get("ops") == []
	var r2: Dictionary = state.source_mods_get_config_folder_state("", "/data/mods")
	proof["config_folder_empty_name_kept"] = r2.get("folder") == "/data/mods/" and r2.get("throws") == false
	var r3: Dictionary = state.source_mods_get_config_folder_state("a/b", "/x")
	proof["config_folder_nested_directory"] = r3.get("folder") == "/x/a/b"
	proof["config_folder_success_no_throw"] = r0.get("throws") == false and r0.get("message") == null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsGetConfigFolderProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
