extends Node

const sector_info_state := preload("res://src/game/SourceSectorInfoState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- SectorInfo.getExport(Item) (N2634):
# SectorInfo.getExport(Item) (core/src/mindustry/game/SectorInfo.java):
# public float getExport(Item item){
# return export.get(item, ExportStat::new).mean;
# Frame: The frame hands the precomputed mean; GD does not create a fresh ExportStat.

	proof['sector_info_get_export_basic'] = sector_info_state.source_sector_info_get_export_state(2.5).get("export") == 2.5
	proof['sector_info_get_export_zero'] = sector_info_state.source_sector_info_get_export_state(0.0).get("export") == 0.0
	proof['sector_info_get_export_is_float'] = typeof(sector_info_state.source_sector_info_get_export_state(2.5).get("export")) == TYPE_FLOAT
	proof['sector_info_get_export_idempotent'] = sector_info_state.source_sector_info_get_export_state(2.5) == sector_info_state.source_sector_info_get_export_state(2.5)
	proof['sector_info_get_export_returns_float'] = typeof(sector_info_state.source_sector_info_get_export_state(1.5).get("export")) == TYPE_FLOAT
	proof['sector_info_get_export_result_has_key'] = sector_info_state.source_sector_info_get_export_state(2.5).has("export")
	proof['sector_info_get_export_result_size_one'] = sector_info_state.source_sector_info_get_export_state(2.5).size() == 1
	proof['sector_info_get_export_negative'] = sector_info_state.source_sector_info_get_export_state(-1.5).get("export") == -1.5

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorInfoGetExportProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
