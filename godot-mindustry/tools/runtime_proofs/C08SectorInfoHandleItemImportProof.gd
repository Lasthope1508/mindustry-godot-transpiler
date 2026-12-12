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

	# --- SectorInfo.handleItemImport(Item, int) (N2716): core/src/mindustry/game/SectorInfo.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var created: Dictionary = state.source_sector_info_handle_item_import_state([], 2, 11)
	proof["import_creates_entry"] = (created.get("imports") as Array).size() == 1 and created.get("imports")[0].get("item") == 2 and created.get("imports")[0].get("counter") == 11.0
	var acc: Dictionary = state.source_sector_info_handle_item_import_state([_stat(2, 3.5, 0.0, false, 0, 0, 0.0)], 2, 2)
	proof["import_accumulates_existing"] = (acc.get("imports") as Array).size() == 1 and acc.get("imports")[0].get("counter") == 5.5
	var other: Dictionary = state.source_sector_info_handle_item_import_state([_stat(2, 1.0, 0.0, false, 0, 0, 0.0), _stat(4, 8.0, 0.0, false, 0, 0, 0.0)], 4, 1)
	proof["import_other_entries_untouched"] = other.get("imports")[0].get("counter") == 1.0 and other.get("imports")[1].get("counter") == 9.0
	var f32: Dictionary = state.source_sector_info_handle_item_import_state([_stat(2, 16777216.0, 0.0, false, 0, 0, 0.0)], 2, 1)
	proof["import_float32_counter"] = f32.get("imports")[0].get("counter") == 16777216.0
	var neg: Dictionary = state.source_sector_info_handle_item_import_state([_stat(2, 2.0, 0.0, false, 0, 0, 0.0)], 2, -6)
	proof["import_negative_amount"] = neg.get("imports")[0].get("counter") == -4.0
	var src: Array = [_stat(2, 1.0, 0.0, false, 0, 0, 0.0)]
	var mutated: Dictionary = state.source_sector_info_handle_item_import_state(src, 2, 5)
	proof["import_input_not_mutated"] = src[0].get("counter") == 1.0 and mutated.get("imports")[0].get("counter") == 6.0
	proof["import_fresh_stat_defaults"] = created.get("imports")[0].get("mean") == 0.0 and created.get("imports")[0].get("loaded") == false and created.get("imports")[0].get("added") == 0 and (created.get("imports")[0].get("means") as Array).size() == 60
	proof["import_two_keys"] = created.size() == 2 and created.get("throws") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorInfoHandleItemImportProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
