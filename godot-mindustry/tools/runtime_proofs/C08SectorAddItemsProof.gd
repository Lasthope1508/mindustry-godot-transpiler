extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _arr_eq(actual: Array, expected: Array) -> bool:
	if actual.size() != expected.size():
		return false
	for i in range(actual.size()):
		if int(actual[i]) != int(expected[i]):
			return false
	return true


func _ready() -> void:
	var proof: Dictionary = {}


	# --- Sector.addItems(ItemSeq) (N2685):
	# core/src/mindustry/type/Sector.java:219-232
	# Frame: is_being_played, has_base, core_present,
	# core_values, core_total, storage_capacity,
	# info_values, info_total, info_storage_capacity,
	# items_values (see the register script).
	var capped: Dictionary = state.source_sector_add_items_state(true, false, true, [10, 0], 10, 15, [1, 1], 2, 100, [10, 5])
	proof["sector_add_items_played_core_capped"] = _arr_eq(capped.get("core_values", []), [15, 5]) and int(capped.get("core_total", -1)) == 20 and _arr_eq(capped.get("info_values", []), [1, 1]) and capped.get("save_info") == false
	var over: Dictionary = state.source_sector_add_items_state(true, false, true, [20], 20, 15, [0], 0, 100, [3])
	proof["sector_add_items_played_over_cap_negative"] = _arr_eq(over.get("core_values", []), [15]) and int(over.get("core_total", -1)) == 15
	var no_core: Dictionary = state.source_sector_add_items_state(true, true, false, [7], 7, 15, [2], 2, 100, [5])
	proof["sector_add_items_played_no_core_noop"] = _arr_eq(no_core.get("core_values", []), [7]) and _arr_eq(no_core.get("info_values", []), [2]) and no_core.get("save_info") == false
	var info: Dictionary = state.source_sector_add_items_state(false, true, false, [7, 7], 14, 15, [2, 0], 2, 10, [5, 5])
	proof["sector_add_items_info_adds_and_saves"] = _arr_eq(info.get("info_values", []), [7, 5]) and int(info.get("info_total", -1)) == 12 and _arr_eq(info.get("core_values", []), [7, 7]) and info.get("save_info") == true
	var checked: Dictionary = state.source_sector_add_items_state(false, true, false, [0], 0, 15, [1], 1, 10, [-5])
	proof["sector_add_items_info_check_negative"] = _arr_eq(checked.get("info_values", []), [0]) and int(checked.get("info_total", 0)) == -4 and checked.get("save_info") == true
	var no_base: Dictionary = state.source_sector_add_items_state(false, false, true, [7], 7, 15, [2], 2, 100, [5])
	proof["sector_add_items_no_base_noop"] = _arr_eq(no_base.get("core_values", []), [7]) and _arr_eq(no_base.get("info_values", []), [2]) and no_base.get("save_info") == false
	var skipped: Dictionary = state.source_sector_add_items_state(true, false, true, [20], 20, 15, [0], 0, 100, [0])
	proof["sector_add_items_zero_entries_skipped"] = _arr_eq(skipped.get("core_values", []), [20]) and int(skipped.get("core_total", -1)) == 20
	var core_in: Array = [10, 0]
	var info_in: Array = [2, 0]
	var items_in: Array = [5, 5]
	state.source_sector_add_items_state(false, true, false, core_in, 10, 15, info_in, 2, 10, items_in)
	proof["sector_add_items_input_not_mutated"] = core_in == [10, 0] and info_in == [2, 0] and items_in == [5, 5]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorAddItemsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
