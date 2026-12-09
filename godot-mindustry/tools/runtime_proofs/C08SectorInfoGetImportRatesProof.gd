extends Node

const sector_info_state := preload("res://src/game/SourceSectorInfoState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- SectorInfo.getImportRates(Planet) (N2640):
# SectorInfo.getImportRates(Planet) (SectorInfo.java:152-157):
#     public float[] getImportRates(Planet planet){
#         if(importRateCache == null){
#             refreshImportRates(planet);
#         }
#         return importRateCache;
# Frame: The import-rate cache is precomputed (refreshImportRates is a void
# cache-mutating side effect and is NOT ported); GD echoes the array.

	proof['get_import_rates_value'] = sector_info_state.source_sector_info_get_import_rates_state([1.5, 0.0, 2.0]).get("import_rates")[0] == 1.5
	proof['get_import_rates_is_array'] = typeof(sector_info_state.source_sector_info_get_import_rates_state([1.5, 0.0, 2.0]).get("import_rates")) == TYPE_ARRAY
	proof['get_import_rates_idempotent'] = sector_info_state.source_sector_info_get_import_rates_state([1.5, 0.0, 2.0]) == sector_info_state.source_sector_info_get_import_rates_state([1.5, 0.0, 2.0])
	proof['get_import_rates_returns_array'] = typeof(sector_info_state.source_sector_info_get_import_rates_state([1.5, 0.0, 2.0]).get("import_rates")) == TYPE_ARRAY
	proof['get_import_rates_result_has_key'] = sector_info_state.source_sector_info_get_import_rates_state([1.5, 0.0, 2.0]).has("import_rates")
	proof['get_import_rates_result_size_one'] = sector_info_state.source_sector_info_get_import_rates_state([1.5, 0.0, 2.0]).size() == 1
	proof['get_import_rates_empty'] = sector_info_state.source_sector_info_get_import_rates_state([]).get("import_rates") == []
	proof['get_import_rates_length'] = sector_info_state.source_sector_info_get_import_rates_state([1.5, 0.0, 2.0]).get("import_rates").size() == 3

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorInfoGetImportRatesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
