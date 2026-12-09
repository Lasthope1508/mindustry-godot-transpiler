extends Node

const sector_info_state := preload("res://src/game/SourceSectorInfoState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- SectorInfo.getImportRate(Planet, Item) (N2634):
# SectorInfo.getImportRate(Planet, Item) (core/src/mindustry/game/SectorInfo.java):
# public float getImportRate(Planet planet, Item item){
# return getImportRates(planet)[item.id];
# Frame: The rates array of getImportRates is precomputed; GD indexes by item.id.

	proof['sector_info_get_import_rate_basic'] = sector_info_state.source_sector_info_get_import_rate_state([0.0, 2.5, 1.0], 1).get("import_rate") == 2.5
	proof['sector_info_get_import_rate_first'] = sector_info_state.source_sector_info_get_import_rate_state([3.0], 0).get("import_rate") == 3.0
	proof['sector_info_get_import_rate_last'] = sector_info_state.source_sector_info_get_import_rate_state([1.0, 2.0, 4.0], 2).get("import_rate") == 4.0
	proof['sector_info_get_import_rate_is_float'] = typeof(sector_info_state.source_sector_info_get_import_rate_state([0.0, 2.5], 1).get("import_rate")) == TYPE_FLOAT
	proof['sector_info_get_import_rate_idempotent'] = sector_info_state.source_sector_info_get_import_rate_state([0.0, 2.5, 1.0], 1) == sector_info_state.source_sector_info_get_import_rate_state([0.0, 2.5, 1.0], 1)
	proof['sector_info_get_import_rate_returns_float'] = typeof(sector_info_state.source_sector_info_get_import_rate_state([3.0], 0).get("import_rate")) == TYPE_FLOAT
	proof['sector_info_get_import_rate_result_has_key'] = sector_info_state.source_sector_info_get_import_rate_state([0.0, 2.5, 1.0], 1).has("import_rate")
	proof['sector_info_get_import_rate_result_size_one'] = sector_info_state.source_sector_info_get_import_rate_state([0.0, 2.5, 1.0], 1).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorInfoGetImportRateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
