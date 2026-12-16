extends Node

const state := preload("res://src/game/SourceSectorInfoState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _stat(item: int, mean: float) -> Dictionary:
	var means: Array = []
	means.resize(60)
	means.fill(mean)
	return {"item": item, "mean": mean, "loaded": true, "counter": 0.0, "added": 60, "last": 0, "means": means}


func _ready() -> void:
	var proof: Dictionary = {}
	var r0: Dictionary = state.source_sector_info_update_state(true, true, [_stat(0, 1.0)], [], null, null, 2, [], [], [1.0, 1.0])
	proof["upd_client_early_return"] = r0.get("early_return") == true and r0.get("ops") == []
	var r1: Dictionary = state.source_sector_info_update_state(false, false, [_stat(0, 1.0)], [], null, null, 2, [], [], [1.0, 1.0])
	proof["upd_no_refresh_no_ops"] = r1.get("early_return") == false and r1.get("ops") == []
	# refresh: production mean 10 raw 4 -> capped 4; export 9 -> min(9, 4+max(-4,0))=4; imports 9 -> rate 3
	var r2: Dictionary = state.source_sector_info_update_state(false, true, [_stat(0, 9.0)], [_stat(0, 9.0)], null, null, 1, [_stat(0, 10.0)], [_stat(0, 4.0)], [3.0])
	proof["upd_refresh_stats_order"] = r2.get("ops").slice(0, 2) == [["update_stats", "export"], ["update_stats", "imports"]]
	proof["upd_deltas_allocated"] = r2.get("core_deltas") == [0] and r2.get("production_deltas") == [0]
	proof["upd_production_capped_by_raw"] = absf(r2.get("production")[0].get("mean") - 59.0 * 4.0 / 60.0) < 0.001
	proof["upd_export_capped"] = absf(r2.get("export")[0].get("mean") - 59.0 * 4.0 / 60.0) < 0.001
	proof["upd_imports_capped_by_rate"] = r2.get("imports")[0].get("mean") == 3.0
	# existing deltas are filled zero after use
	var r3: Dictionary = state.source_sector_info_update_state(false, true, [], [], [7, 8], [9, 10], 2, [], [], [1.0, 1.0])
	proof["upd_deltas_filled_zero"] = r3.get("core_deltas") == [0, 0] and r3.get("production_deltas") == [0, 0] and r3.get("production").size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorInfoUpdateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
