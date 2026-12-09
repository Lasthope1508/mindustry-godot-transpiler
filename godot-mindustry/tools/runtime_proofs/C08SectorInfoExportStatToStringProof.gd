extends Node

const sector_info_state := preload("res://src/game/SourceSectorInfoState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- SectorInfo.ExportStat.toString() (N2640):
# SectorInfo.ExportStat.toString() (SectorInfo.java:362-364):
#         public String toString(){
#             return mean + "";
# Frame: Java Float.toString is precomputed -- GD must NOT call str() on a
# float (str(2.0) is "2", Java gives "2.0"); GD echoes the string verbatim.

	proof['to_string_value'] = sector_info_state.source_sector_info_export_stat_to_string_state("2.0").get("to_string") == "2.0"
	proof['to_string_is_string'] = typeof(sector_info_state.source_sector_info_export_stat_to_string_state("2.0").get("to_string")) == TYPE_STRING
	proof['to_string_idempotent'] = sector_info_state.source_sector_info_export_stat_to_string_state("2.0") == sector_info_state.source_sector_info_export_stat_to_string_state("2.0")
	proof['to_string_returns_string'] = typeof(sector_info_state.source_sector_info_export_stat_to_string_state("2.0").get("to_string")) == TYPE_STRING
	proof['to_string_result_has_key'] = sector_info_state.source_sector_info_export_stat_to_string_state("2.0").has("to_string")
	proof['to_string_result_size_one'] = sector_info_state.source_sector_info_export_stat_to_string_state("2.0").size() == 1
	proof['to_string_zero'] = sector_info_state.source_sector_info_export_stat_to_string_state("0.0").get("to_string") == "0.0"
	proof['to_string_fraction'] = sector_info_state.source_sector_info_export_stat_to_string_state("1.5").get("to_string") == "1.5"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorInfoExportStatToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
