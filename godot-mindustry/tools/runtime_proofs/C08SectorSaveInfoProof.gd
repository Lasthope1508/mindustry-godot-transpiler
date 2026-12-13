extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Sector.saveInfo() (N2757, core/src/mindustry/type/Sector.java)
	var info: Dictionary = {"waves": 2}
	var result: Dictionary = state.source_sector_save_info_state("serpulo", 15, info)
	proof["sector_save_info_key"] = result.get("settings_ops")[0].get("key") == "serpulo-s-15-info"
	proof["sector_save_info_op_name"] = result.get("settings_ops")[0].get("op") == "put_json"
	proof["sector_save_info_value_identity"] = is_same(result.get("settings_ops")[0].get("value"), info)
	proof["sector_save_info_single_op"] = result.get("settings_ops").size() == 1
	proof["sector_save_info_empty_planet"] = state.source_sector_save_info_state("", 0, info).get("settings_ops")[0].get("key") == "-s-0-info"
	proof["sector_save_info_id_in_key"] = state.source_sector_save_info_state("erekir", 7, info).get("settings_ops")[0].get("key") == "erekir-s-7-info"
	proof["sector_save_info_op_shape"] = result.get("settings_ops")[0].keys() == ["op", "key", "value"]
	proof["sector_save_info_result_keys"] = result.keys() == ["settings_ops"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorSaveInfoProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
