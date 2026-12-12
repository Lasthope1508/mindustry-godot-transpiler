extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Sector.clearInfo() (N2736, core/src/mindustry/type/Sector.java)
	var info: Dictionary = {"name": "old", "waves": true}
	var r: Dictionary = state.source_sector_clear_info_state("serpulo", 15, info)
	proof["sector_clear_info_key"] = r.get("settings_ops")[0].get("key") == "serpulo-s-15-info"
	proof["sector_clear_info_op"] = r.get("settings_ops")[0].get("op") == "remove"
	proof["sector_clear_info_fresh"] = r.get("info") == {}
	proof["sector_clear_info_not_same"] = not is_same(r.get("info"), info)
	proof["sector_clear_info_input_untouched"] = info == {"name": "old", "waves": true}
	proof["sector_clear_info_zero_id"] = state.source_sector_clear_info_state("erekir", 0, info).get("settings_ops")[0].get("key") == "erekir-s-0-info"
	proof["sector_clear_info_op_shape"] = r.get("settings_ops")[0].keys() == ["op", "key"]
	proof["sector_clear_info_single_op"] = r.get("settings_ops").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorClearInfoProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
