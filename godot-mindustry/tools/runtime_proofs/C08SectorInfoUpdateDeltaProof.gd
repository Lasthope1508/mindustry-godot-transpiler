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

	var loaded_entry := _stat(1, 7.0, 0.0, true, 2, 2, 0.0)
	loaded_entry["means"][0] = 10.0
	loaded_entry["means"][1] = 20.0
	var loaded: Dictionary = state.source_sector_info_update_delta_state(1, [loaded_entry], [0, 40])
	proof["update_delta_loaded_adds"] = loaded.get("stats")[0].get("mean") == PackedFloat32Array([70.0 / 3.0])[0] and loaded.get("stats")[0].get("counter") == 7.0 and loaded.get("stats")[0].get("added") == 3 and loaded.get("stats")[0].get("means")[2] == 40.0
	var unloaded: Dictionary = state.source_sector_info_update_delta_state(1, [_stat(1, 0.0, 3.0, false, 0, 59, 0.0)], [0, 61])
	proof["update_delta_unloaded_fills"] = unloaded.get("stats")[0].get("loaded") == true and unloaded.get("stats")[0].get("added") == 60 and unloaded.get("stats")[0].get("means")[59] == 61.0 and unloaded.get("stats")[0].get("mean") == PackedFloat32Array([238.0 / 60.0])[0]
	var fresh: Dictionary = state.source_sector_info_update_delta_state(2, [], [0, 0, 30])
	proof["update_delta_fresh_get_or_new"] = fresh.get("stats").size() == 1 and fresh.get("stats")[0].get("item") == 2 and fresh.get("stats")[0].get("mean") == 0.5 and fresh.get("stats")[0].get("added") == 60
	var negative: Dictionary = state.source_sector_info_update_delta_state(0, [_stat(0, 0.0, 2.0, true, 60, 0, 2.0)], [-60])
	proof["update_delta_negative_sample"] = negative.get("stats")[0].get("mean") == PackedFloat32Array([58.0 / 60.0])[0] and negative.get("stats")[0].get("means")[0] == -60.0
	var oob_fill: Dictionary = state.source_sector_info_update_delta_state(5, [_stat(5, 0.0, 4.0, false, 0, 0, 0.0)], [1, 2])
	proof["update_delta_oob_throws_after_fill"] = oob_fill.get("throws") == true and oob_fill.get("stats")[0].get("loaded") == true and oob_fill.get("stats")[0].get("means")[0] == 4.0
	var oob_fresh: Dictionary = state.source_sector_info_update_delta_state(3, [], [1])
	proof["update_delta_oob_fresh_appended"] = oob_fresh.get("throws") == true and oob_fresh.get("stats").size() == 1 and oob_fresh.get("stats")[0].get("loaded") == true
	var other: Dictionary = state.source_sector_info_update_delta_state(1, [_stat(0, 9.0, 1.0, true, 60, 0, 1.0), _stat(1, 0.0, 0.0, true, 60, 0, 0.0)], [0, 60])
	proof["update_delta_other_entries_untouched"] = other.get("stats")[0].get("counter") == 9.0 and other.get("stats")[0].get("mean") == 1.0 and other.get("stats")[1].get("mean") == 1.0
	var empty_deltas: Dictionary = state.source_sector_info_update_delta_state(0, [_stat(0, 0.0, 2.0, true, 60, 0, 2.0)], [])
	proof["update_delta_empty_deltas_throws"] = empty_deltas.get("throws") == true and empty_deltas.get("stats")[0].get("mean") == 2.0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorInfoUpdateDeltaProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
