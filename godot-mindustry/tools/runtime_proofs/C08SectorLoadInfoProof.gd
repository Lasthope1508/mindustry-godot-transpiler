extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Sector.loadInfo() (N2757, core/src/mindustry/type/Sector.java)
	var copper: Dictionary = {"kind": "item", "name": "copper"}
	var block_water: Dictionary = {"kind": "block", "name": "water"}
	var loaded: Dictionary = {"resources": [copper, block_water, null]}
	var result: Dictionary = state.source_sector_load_info_state("serpulo", 15, loaded)
	proof["sector_load_info_key"] = result.get("settings_ops")[0].get("key") == "serpulo-s-15-info"
	proof["sector_load_info_water_fix"] = result.get("info").get("resources") == [copper, {"kind": "liquid", "name": "water"}]
	proof["sector_load_info_null_filtered"] = not result.get("info").get("resources").has(null)
	proof["sector_load_info_no_water_unchanged"] = state.source_sector_load_info_state("serpulo", 1, {"resources": [copper]}).get("info").get("resources") == [copper]
	var duplicate: Dictionary = state.source_sector_load_info_state("serpulo", 2, {"resources": [block_water, block_water]})
	proof["sector_load_info_duplicate_water_first_only"] = duplicate.get("info").get("resources") == [block_water, {"kind": "liquid", "name": "water"}]
	proof["sector_load_info_input_not_mutated"] = loaded.get("resources").size() == 3
	proof["sector_load_info_entry_identity"] = is_same(result.get("info").get("resources")[0], copper)
	proof["sector_load_info_default_marker"] = result.get("settings_ops")[0].get("default") == "sector_info_new"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorLoadInfoProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
