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

	# --- SectorInfo.handleItemExport(ItemStack) (N2716): core/src/mindustry/game/SectorInfo.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var created: Dictionary = state.source_sector_info_handle_item_export_stack_state([], 3, 7)
	var created_entries: Array = created.get("export")
	proof["export_stack_creates_entry"] = created_entries.size() == 1 and created_entries[0].get("item") == 3 and created_entries[0].get("counter") == 7.0
	proof["export_stack_fresh_stat_defaults"] = created_entries[0].get("mean") == 0.0 and created_entries[0].get("loaded") == false and created_entries[0].get("added") == 0 and created_entries[0].get("last") == 0 and (created_entries[0].get("means") as Array).size() == 60
	var acc: Dictionary = state.source_sector_info_handle_item_export_stack_state([_stat(3, 2.5, 0.0, false, 0, 0, 0.0)], 3, 4)
	proof["export_stack_accumulates_existing"] = (acc.get("export") as Array).size() == 1 and acc.get("export")[0].get("counter") == 6.5
	var other: Dictionary = state.source_sector_info_handle_item_export_stack_state([_stat(1, 9.0, 0.0, false, 0, 0, 0.0), _stat(3, 1.0, 0.0, false, 0, 0, 0.0)], 3, 2)
	proof["export_stack_other_entries_untouched"] = other.get("export")[0].get("item") == 1 and other.get("export")[0].get("counter") == 9.0 and other.get("export")[1].get("counter") == 3.0
	var f32: Dictionary = state.source_sector_info_handle_item_export_stack_state([_stat(3, 16777216.0, 0.0, false, 0, 0, 0.0)], 3, 1)
	proof["export_stack_float32_counter"] = f32.get("export")[0].get("counter") == 16777216.0
	var neg: Dictionary = state.source_sector_info_handle_item_export_stack_state([_stat(3, 5.0, 0.0, false, 0, 0, 0.0)], 3, -8)
	proof["export_stack_negative_amount"] = neg.get("export")[0].get("counter") == -3.0
	var src: Array = [_stat(3, 2.5, 0.0, false, 0, 0, 0.0)]
	proof["export_stack_delegates_to_sibling"] = state.source_sector_info_handle_item_export_stack_state(src, 3, 4) == state.source_sector_info_handle_item_export_state(src, 3, 4)
	proof["export_stack_two_keys"] = created.size() == 2 and created.get("throws") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorInfoHandleItemExportStackProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
