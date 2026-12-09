extends Node

const sector_info_state := preload("res://src/game/SourceSectorInfoState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# SectorInfo.anyExports() (N2647):
# SectorInfo.anyExports() (SectorInfo.java:329-334):
#     public boolean anyExports(){
#         if(export.size == 0) return false;
#         returnf = 0f;
#         export.each((i, e) -> returnf += e.mean);
#         return returnf >= 0.01f;
#     }
# Frame: the export means arrive precomputed as a float
# array; the scratch field `returnf` must NOT become a
# GD field -- GD sums into a local.

	proof['any_true'] = sector_info_state.source_sector_info_any_exports_state([0.02]).get("any_exports") == true
	proof['any_is_bool'] = typeof(sector_info_state.source_sector_info_any_exports_state([0.02]).get("any_exports")) == TYPE_BOOL
	proof['any_idempotent'] = sector_info_state.source_sector_info_any_exports_state([0.02]) == sector_info_state.source_sector_info_any_exports_state([0.02])
	proof['any_returns_bool'] = typeof(sector_info_state.source_sector_info_any_exports_state([0.02]).get("any_exports")) == TYPE_BOOL
	proof['any_result_has_key'] = sector_info_state.source_sector_info_any_exports_state([0.02]).has("any_exports")
	proof['any_result_size_one'] = sector_info_state.source_sector_info_any_exports_state([0.02]).size() == 1
	proof['any_empty'] = sector_info_state.source_sector_info_any_exports_state([]).get("any_exports") == false
	proof['any_below'] = sector_info_state.source_sector_info_any_exports_state([0.004, 0.004]).get("any_exports") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorInfoAnyExportsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
