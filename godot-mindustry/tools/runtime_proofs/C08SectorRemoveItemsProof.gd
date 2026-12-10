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


	# --- Sector.removeItems(ItemSeq) (N2685):
	# core/src/mindustry/type/Sector.java:207-211
	var info: Dictionary = state.source_sector_remove_items_state(false, true, false, [0, 0], 0, 15, [10, 5], 15, 100, [3, 5], 8)
	proof["sector_remove_items_info_removes"] = _arr_eq(info.get("info_values", []), [7, 0]) and int(info.get("info_total", -1)) == 7 and info.get("save_info") == true and _arr_eq(info.get("copy", {}).get("values", []), [-3, -5]) and int(info.get("copy", {}).get("total", 0)) == -8
	var played: Dictionary = state.source_sector_remove_items_state(true, false, true, [10], 10, 15, [0], 0, 100, [20], 20)
	proof["sector_remove_items_played_core_negative"] = _arr_eq(played.get("core_values", []), [-10]) and int(played.get("core_total", 0)) == -10 and played.get("save_info") == false
	var inconsistent: Dictionary = state.source_sector_remove_items_state(false, false, false, [0, 0], 0, 15, [0, 0], 0, 100, [3, 0], 100)
	proof["sector_remove_items_copy_total_inconsistent"] = _arr_eq(inconsistent.get("copy", {}).get("values", []), [-3, 0]) and int(inconsistent.get("copy", {}).get("total", 0)) == 94
	var skipped: Dictionary = state.source_sector_remove_items_state(false, false, false, [0, 0], 0, 15, [0, 0], 0, 100, [0, 4], 4)
	proof["sector_remove_items_zero_entries_skipped"] = _arr_eq(skipped.get("copy", {}).get("values", []), [0, -4]) and int(skipped.get("copy", {}).get("total", 0)) == -4
	var no_base: Dictionary = state.source_sector_remove_items_state(false, false, true, [7], 7, 15, [2], 2, 100, [5], 5)
	proof["sector_remove_items_no_base_noop"] = _arr_eq(no_base.get("info_values", []), [2]) and no_base.get("save_info") == false and _arr_eq(no_base.get("copy", {}).get("values", []), [-5])
	var no_core: Dictionary = state.source_sector_remove_items_state(true, true, false, [7], 7, 15, [2], 2, 100, [5], 5)
	proof["sector_remove_items_played_no_core_noop"] = _arr_eq(no_core.get("core_values", []), [7]) and _arr_eq(no_core.get("info_values", []), [2]) and no_core.get("save_info") == false
	var checked: Dictionary = state.source_sector_remove_items_state(false, true, false, [0], 0, 15, [2], 2, 10, [5], 5)
	proof["sector_remove_items_info_check_negative"] = _arr_eq(checked.get("info_values", []), [0]) and int(checked.get("info_total", 0)) == -3 and checked.get("save_info") == true
	var items_in: Array = [3, 5]
	var info_in: Array = [10, 5]
	state.source_sector_remove_items_state(false, true, false, [0, 0], 0, 15, info_in, 15, 100, items_in, 8)
	proof["sector_remove_items_input_not_mutated"] = items_in == [3, 5] and info_in == [10, 5]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorRemoveItemsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
