extends Node

const sector_info_state := preload("res://src/game/SourceSectorInfoState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# SectorInfo.importStats(Planet) (N2647):
# SectorInfo.importStats(Planet) (SectorInfo.java:338-342):
#     public ObjectMap<Item, ExportStat> importStats(Planet planet){
#         ObjectMap<Item, ExportStat> imports = new ObjectMap<>();
#         eachImport(planet, sector -> sector.info.export.each((item, stat) -> imports.get(item, ExportStat::new).mean += stat.mean));
#         return imports;
#     }
# Frame: eachImport's sector walk arrives precomputed --
# an array of sectors, each with its export entries
# {item, mean}; GD sums the means per item.

	proof['imports_value'] = sector_info_state.source_sector_info_import_stats_state([{"exports": [{"item": "copper", "mean": 1.5}]}, {"exports": [{"item": "copper", "mean": 2.0}, {"item": "lead", "mean": 0.5}]}]).get("imports") == {"copper": 3.5, "lead": 0.5}
	proof['imports_is_dict'] = typeof(sector_info_state.source_sector_info_import_stats_state([{"exports": [{"item": "copper", "mean": 1.5}]}]).get("imports")) == TYPE_DICTIONARY
	proof['imports_idempotent'] = sector_info_state.source_sector_info_import_stats_state([{"exports": [{"item": "copper", "mean": 1.5}]}]) == sector_info_state.source_sector_info_import_stats_state([{"exports": [{"item": "copper", "mean": 1.5}]}])
	proof['imports_returns_dict'] = typeof(sector_info_state.source_sector_info_import_stats_state([{"exports": [{"item": "copper", "mean": 1.5}]}]).get("imports")) == TYPE_DICTIONARY
	proof['imports_result_has_key'] = sector_info_state.source_sector_info_import_stats_state([{"exports": [{"item": "copper", "mean": 1.5}]}]).has("imports")
	proof['imports_result_size_one'] = sector_info_state.source_sector_info_import_stats_state([{"exports": [{"item": "copper", "mean": 1.5}]}]).size() == 1
	proof['imports_empty'] = sector_info_state.source_sector_info_import_stats_state([]).get("imports") == {}
	proof['imports_single_sector'] = sector_info_state.source_sector_info_import_stats_state([{"exports": [{"item": "copper", "mean": 1.0}, {"item": "lead", "mean": 2.0}]}]).get("imports") == {"copper": 1.0, "lead": 2.0}

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorInfoImportStatsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
