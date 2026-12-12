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

	# --- SectorInfo.handleItemExport(Item, int) (N2716): core/src/mindustry/game/SectorInfo.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var created: Dictionary = state.source_sector_info_handle_item_export_state([_stat(1, 9.0, 0.0, false, 0, 0, 0.0)], 9, 4)
	proof["export_creates_entry_appended_last"] = (created.get("export") as Array).size() == 2 and created.get("export")[1].get("item") == 9 and created.get("export")[1].get("counter") == 4.0
	var acc: Dictionary = state.source_sector_info_handle_item_export_state([_stat(3, 1.0, 0.0, false, 0, 0, 0.0)], 3, 1)
	proof["export_existing_not_duplicated"] = (acc.get("export") as Array).size() == 1 and acc.get("export")[0].get("counter") == 2.0
	var narrowed: Dictionary = state.source_sector_info_handle_item_export_state([_stat(3, 0.1, 0.0, false, 0, 0, 0.0)], 3, 0)
	proof["export_counter_float32_narrowed"] = narrowed.get("export")[0].get("counter") == PackedFloat32Array([0.1])[0] and narrowed.get("export")[0].get("counter") != 0.1
	var src: Array = [_stat(3, 1.0, 0.0, false, 0, 0, 0.0)]
	var mutated: Dictionary = state.source_sector_info_handle_item_export_state(src, 3, 5)
	proof["export_input_not_mutated"] = src[0].get("counter") == 1.0 and mutated.get("export")[0].get("counter") == 6.0
	var zero: Dictionary = state.source_sector_info_handle_item_export_state([], 5, 0)
	proof["export_zero_amount_creates"] = (zero.get("export") as Array).size() == 1 and zero.get("export")[0].get("counter") == 0.0
	var large: Dictionary = state.source_sector_info_handle_item_export_state([], 5, 16777217)
	proof["export_large_amount_float32"] = large.get("export")[0].get("counter") == 16777216.0
	var untouched: Dictionary = state.source_sector_info_handle_item_export_state([_stat(3, 1.0, 2.0, true, 60, 4, 2.0)], 3, 3)
	proof["export_mean_loaded_untouched"] = untouched.get("export")[0].get("counter") == 4.0 and untouched.get("export")[0].get("mean") == 2.0 and untouched.get("export")[0].get("loaded") == true and untouched.get("export")[0].get("added") == 60 and untouched.get("export")[0].get("last") == 4
	proof["export_two_keys"] = zero.size() == 2 and zero.get("throws") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorInfoHandleItemExportProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
