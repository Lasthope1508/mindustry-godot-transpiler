extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Schematic.createSteamFolder(String) (N2757, core/src/mindustry/game/Schematic.java)
	var file: Dictionary = {"path": "a.msch"}
	var result: Dictionary = state.source_schematic_create_steam_folder_state("/tmp", "42", file, "msch")
	proof["schematic_create_steam_folder_path"] = result.get("directory") == "/tmp/schematic_42/schematic.msch"
	proof["schematic_create_steam_folder_single_op"] = result.get("ops").size() == 1
	proof["schematic_create_steam_folder_op_name"] = result.get("ops")[0].get("op") == "copy_to"
	proof["schematic_create_steam_folder_source_identity"] = is_same(result.get("ops")[0].get("source"), file)
	proof["schematic_create_steam_folder_destination"] = result.get("ops")[0].get("destination") == result.get("directory")
	proof["schematic_create_steam_folder_empty_id"] = state.source_schematic_create_steam_folder_state("/tmp", "", file, "msch").get("directory") == "/tmp/schematic_/schematic.msch"
	proof["schematic_create_steam_folder_extension"] = state.source_schematic_create_steam_folder_state("/tmp", "1", file, "xyz").get("directory").ends_with("schematic.xyz")
	proof["schematic_create_steam_folder_result_keys"] = result.keys() == ["directory", "ops"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicCreateSteamFolderProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
