extends Node

const state := preload("res://src/game/SourceSectorInfoState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")

func _sector(id: int, exports: Array) -> Dictionary:
	return {"sector": id, "has_base": true, "is_self": false, "destination_present": true, "destination_is_self": true, "any_exports": true, "exports": exports}


func _ready() -> void:
	var proof: Dictionary = {}

	var null_cache: Dictionary = state.source_sector_info_refresh_import_rates_state([], false, 3, [_sector(1, [{"item": 0, "mean": 1.5}, {"item": 2, "mean": 2.25}])])
	proof["refresh_null_cache_allocates_and_sums"] = null_cache.get("import_rate_cache") == [1.5, 0.0, 2.25] and null_cache.get("throws") == false
	var stale: Dictionary = state.source_sector_info_refresh_import_rates_state([9.0, 9.0], true, 3, [])
	proof["refresh_stale_length_reallocates"] = stale.get("import_rate_cache") == [0.0, 0.0, 0.0]
	var same_len: Dictionary = state.source_sector_info_refresh_import_rates_state([9.0, 9.0, 9.0], true, 3, [_sector(1, [{"item": 1, "mean": 4.0}])])
	proof["refresh_same_length_zero_fills"] = same_len.get("import_rate_cache") == [0.0, 4.0, 0.0]
	var accum: Dictionary = state.source_sector_info_refresh_import_rates_state([], false, 1, [_sector(1, [{"item": 0, "mean": 0.1}]), _sector(2, [{"item": 0, "mean": 0.1}])])
	proof["refresh_accumulates_float32"] = accum.get("import_rate_cache")[0] == PackedFloat32Array([0.2])[0]
	var no_base := _sector(1, [{"item": 0, "mean": 5.0}])
	no_base["has_base"] = false
	var self_sector := _sector(2, [{"item": 0, "mean": 5.0}])
	self_sector["is_self"] = true
	var wrong_dest := _sector(3, [{"item": 0, "mean": 5.0}])
	wrong_dest["destination_is_self"] = false
	var skipped: Dictionary = state.source_sector_info_refresh_import_rates_state([], false, 1, [no_base, self_sector, wrong_dest])
	proof["refresh_skips_unvisited_sectors"] = skipped.get("import_rate_cache") == [0.0]
	var no_exports := _sector(1, [{"item": 0, "mean": 5.0}])
	no_exports["any_exports"] = false
	var no_dest := _sector(2, [{"item": 0, "mean": 5.0}])
	no_dest["destination_present"] = false
	no_dest["destination_is_self"] = false
	var skipped2: Dictionary = state.source_sector_info_refresh_import_rates_state([], false, 1, [no_exports, no_dest])
	proof["refresh_skips_no_exports_or_destination"] = skipped2.get("import_rate_cache") == [0.0]
	var oob: Dictionary = state.source_sector_info_refresh_import_rates_state([], false, 2, [_sector(1, [{"item": 0, "mean": 1.0}, {"item": 5, "mean": 2.0}])])
	proof["refresh_oob_item_throws_partial"] = oob.get("throws") == true and oob.get("import_rate_cache") == [1.0, 0.0]
	var negative: Dictionary = state.source_sector_info_refresh_import_rates_state([], false, -1, [])
	proof["refresh_negative_size_throws"] = negative.get("throws") == true and negative.get("import_rate_cache") == []

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorInfoRefreshImportRatesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
