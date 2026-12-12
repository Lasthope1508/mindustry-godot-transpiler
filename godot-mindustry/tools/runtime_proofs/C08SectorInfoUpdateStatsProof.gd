extends Node

const state := preload("res://src/game/SourceSectorInfoState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")

func _stat(item: int, counter: float, mean: float, loaded: bool, added: int, last: int, fill_value: float) -> Dictionary:
	var means: Array = []
	means.resize(60)
	means.fill(fill_value)
	return {"item": item, "counter": counter, "mean": mean, "loaded": loaded, "means": means, "added": added, "last": last}


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SectorInfo.updateStats(ObjectMap<Item, ExportStat>) (N2716): core/src/mindustry/game/SectorInfo.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var full: Dictionary = state.source_sector_info_update_stats_state([_stat(1, 30.0, 0.0, true, 60, 0, 2.0)])
	proof["update_stats_full_window_mean"] = full.get("stats")[0].get("mean") == PackedFloat32Array([148.0 / 60.0])[0] and full.get("stats")[0].get("counter") == 0.0 and full.get("stats")[0].get("means")[0] == 30.0
	var unloaded: Dictionary = state.source_sector_info_update_stats_state([_stat(1, 63.0, 3.0, false, 0, 0, 0.0)])
	proof["update_stats_unloaded_fills_then_adds"] = unloaded.get("stats")[0].get("loaded") == true and unloaded.get("stats")[0].get("added") == 60 and unloaded.get("stats")[0].get("mean") == 4.0 and unloaded.get("stats")[0].get("means")[0] == 63.0 and unloaded.get("stats")[0].get("means")[1] == 3.0
	var clamped: Dictionary = state.source_sector_info_update_stats_state([_stat(1, -5.0, 0.0, true, 60, 10, 0.0)])
	proof["update_stats_negative_counter_clamped"] = clamped.get("stats")[0].get("mean") == 0.0 and clamped.get("stats")[0].get("counter") == 0.0 and clamped.get("stats")[0].get("means")[10] == 0.0
	var partial_entry: Dictionary = _stat(1, 30.0, 0.0, true, 2, 2, 0.0)
	partial_entry["means"][0] = 10.0
	partial_entry["means"][1] = 20.0
	var partial: Dictionary = state.source_sector_info_update_stats_state([partial_entry])
	proof["update_stats_partial_window_raw_mean"] = partial.get("stats")[0].get("mean") == 20.0 and partial.get("stats")[0].get("added") == 3 and partial.get("stats")[0].get("last") == 3 and partial.get("stats")[0].get("means")[2] == 30.0
	var wraps: Dictionary = state.source_sector_info_update_stats_state([_stat(1, 60.0, 0.0, true, 60, 59, 0.0)])
	proof["update_stats_last_wraps"] = wraps.get("stats")[0].get("last") == 0 and wraps.get("stats")[0].get("means")[59] == 60.0 and wraps.get("stats")[0].get("mean") == 1.0
	var fill_last: Dictionary = state.source_sector_info_update_stats_state([_stat(1, 61.0, 1.0, false, 0, 59, 0.0)])
	proof["update_stats_fill_preserves_last"] = fill_last.get("stats")[0].get("means")[59] == 61.0 and fill_last.get("stats")[0].get("last") == 0 and fill_last.get("stats")[0].get("mean") == 2.0 and fill_last.get("stats")[0].get("loaded") == true
	var nan_case: Dictionary = state.source_sector_info_update_stats_state([_stat(1, NAN, 0.0, true, 60, 0, 0.0)])
	proof["update_stats_nan_counter"] = is_nan(nan_case.get("stats")[0].get("mean")) and nan_case.get("stats")[0].get("counter") == 0.0
	var empty: Dictionary = state.source_sector_info_update_stats_state([])
	proof["update_stats_empty_two_keys"] = empty.size() == 2 and empty.get("stats") == [] and empty.get("throws") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorInfoUpdateStatsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
