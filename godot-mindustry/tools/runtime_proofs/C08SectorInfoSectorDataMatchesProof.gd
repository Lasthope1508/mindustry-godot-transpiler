extends Node

const sector_info_state := preload("res://src/game/SourceSectorInfoState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- SectorInfo.sectorDataMatches(Sector) (N2640):
# SectorInfo.sectorDataMatches(Sector) (SectorInfo.java:98-103):
#     public boolean sectorDataMatches(Sector sector){
#         if(sector.preset != null && (sector.preset.generator.map.width != lastWidth || sector.preset.generator.map.height != lastHeight)){
#             return false;
#         }
#         return Structs.eq(sector.preset == null ? null : sector.preset.name, lastPresetName);
# Frame: The frame hands the preset presence, the preset map width/height,
# the last saved width/height and the preset names already read; Structs.eq
# is a null-safe comparison and GD == is null-safe too.

	proof['sector_data_matches_value'] = sector_info_state.source_sector_info_sector_data_matches_state(true, 200, 200, 200, 200, "serpulo", "serpulo").get("matches") == true
	proof['sector_data_matches_is_bool'] = typeof(sector_info_state.source_sector_info_sector_data_matches_state(true, 200, 200, 200, 200, "serpulo", "serpulo").get("matches")) == TYPE_BOOL
	proof['sector_data_matches_idempotent'] = sector_info_state.source_sector_info_sector_data_matches_state(true, 200, 200, 200, 200, "serpulo", "serpulo") == sector_info_state.source_sector_info_sector_data_matches_state(true, 200, 200, 200, 200, "serpulo", "serpulo")
	proof['sector_data_matches_returns_bool'] = typeof(sector_info_state.source_sector_info_sector_data_matches_state(true, 200, 200, 200, 200, "serpulo", "serpulo").get("matches")) == TYPE_BOOL
	proof['sector_data_matches_result_has_key'] = sector_info_state.source_sector_info_sector_data_matches_state(true, 200, 200, 200, 200, "serpulo", "serpulo").has("matches")
	proof['sector_data_matches_result_size_one'] = sector_info_state.source_sector_info_sector_data_matches_state(true, 200, 200, 200, 200, "serpulo", "serpulo").size() == 1
	proof['sector_data_matches_mismatch_false'] = sector_info_state.source_sector_info_sector_data_matches_state(true, 201, 200, 200, 200, "serpulo", "serpulo").get("matches") == false
	proof['sector_data_matches_null_preset'] = sector_info_state.source_sector_info_sector_data_matches_state(false, 200, 200, 200, 200, null, null).get("matches") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorInfoSectorDataMatchesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
