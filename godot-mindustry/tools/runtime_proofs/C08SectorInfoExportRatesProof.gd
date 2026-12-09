extends Node

const sector_info_state := preload("res://src/game/SourceSectorInfoState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# SectorInfo.exportRates() (N2647):
# SectorInfo.exportRates() (SectorInfo.java:323-327):
#     public ObjectFloatMap<Item> exportRates(){
#         ObjectFloatMap<Item> map = new ObjectFloatMap<>();
#         export.each((item, value) -> map.put(item, value.mean));
#         return map;
#     }
# Frame: the export map arrives precomputed as an array
# of {item, mean} entries; GD builds the item -> mean
# dictionary (map.put overwrites a duplicate item).

	proof['rates_value'] = sector_info_state.source_sector_info_export_rates_state([{"item": "copper", "mean": 2.5}, {"item": "lead", "mean": 0.5}]).get("rates") == {"copper": 2.5, "lead": 0.5}
	proof['rates_is_dict'] = typeof(sector_info_state.source_sector_info_export_rates_state([{"item": "copper", "mean": 2.5}]).get("rates")) == TYPE_DICTIONARY
	proof['rates_idempotent'] = sector_info_state.source_sector_info_export_rates_state([{"item": "copper", "mean": 2.5}]) == sector_info_state.source_sector_info_export_rates_state([{"item": "copper", "mean": 2.5}])
	proof['rates_returns_dict'] = typeof(sector_info_state.source_sector_info_export_rates_state([{"item": "copper", "mean": 2.5}]).get("rates")) == TYPE_DICTIONARY
	proof['rates_result_has_key'] = sector_info_state.source_sector_info_export_rates_state([{"item": "copper", "mean": 2.5}]).has("rates")
	proof['rates_result_size_one'] = sector_info_state.source_sector_info_export_rates_state([{"item": "copper", "mean": 2.5}]).size() == 1
	proof['rates_empty'] = sector_info_state.source_sector_info_export_rates_state([]).get("rates") == {}
	proof['rates_overwrite'] = sector_info_state.source_sector_info_export_rates_state([{"item": "copper", "mean": 1.0}, {"item": "copper", "mean": 3.0}]).get("rates") == {"copper": 3.0}

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorInfoExportRatesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
