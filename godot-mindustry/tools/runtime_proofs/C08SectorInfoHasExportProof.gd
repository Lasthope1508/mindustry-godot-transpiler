extends Node

const sector_info_state := preload("res://src/game/SourceSectorInfoState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- SectorInfo.hasExport(Item) (N2640):
# SectorInfo.hasExport(Item) (SectorInfo.java:136-139):
#     public boolean hasExport(Item item){
#         var exp = export.get(item);
#         return exp != null && exp.mean > 0f;
# Frame: The frame hands the export-stat presence and its precomputed mean;
# GD only evaluates the one-line boolean verbatim.

	proof['has_export_value'] = sector_info_state.source_sector_info_has_export_state(true, 2.5).get("has_export") == true
	proof['has_export_is_bool'] = typeof(sector_info_state.source_sector_info_has_export_state(true, 2.5).get("has_export")) == TYPE_BOOL
	proof['has_export_idempotent'] = sector_info_state.source_sector_info_has_export_state(true, 2.5) == sector_info_state.source_sector_info_has_export_state(true, 2.5)
	proof['has_export_returns_bool'] = typeof(sector_info_state.source_sector_info_has_export_state(true, 2.5).get("has_export")) == TYPE_BOOL
	proof['has_export_result_has_key'] = sector_info_state.source_sector_info_has_export_state(true, 2.5).has("has_export")
	proof['has_export_result_size_one'] = sector_info_state.source_sector_info_has_export_state(true, 2.5).size() == 1
	proof['has_export_absent_false'] = sector_info_state.source_sector_info_has_export_state(false, 2.5).get("has_export") == false
	proof['has_export_zero_mean_false'] = sector_info_state.source_sector_info_has_export_state(true, 0.0).get("has_export") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorInfoHasExportProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
