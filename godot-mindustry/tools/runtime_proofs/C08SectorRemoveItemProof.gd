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


	# --- Sector.removeItem(Item, int) (N2685):
	# core/src/mindustry/type/Sector.java:213-217
	var info: Dictionary = state.source_sector_remove_item_state(false, true, false, [0, 0], 0, 15, [10, 5], 15, 100, 0, 3, 2)
	proof["sector_remove_item_info_removes"] = _arr_eq(info.get("info_values", []), [7, 5]) and int(info.get("info_total", -1)) == 12 and info.get("save_info") == true
	var played: Dictionary = state.source_sector_remove_item_state(true, false, true, [10, 0], 10, 15, [0, 0], 0, 100, 1, 4, 2)
	proof["sector_remove_item_played_core_removes"] = _arr_eq(played.get("core_values", []), [10, -4]) and int(played.get("core_total", -1)) == 6 and played.get("save_info") == false
	var negative: Dictionary = state.source_sector_remove_item_state(false, true, false, [0], 0, 15, [2], 2, 100, 0, -5, 1)
	proof["sector_remove_item_negative_amount_adds"] = _arr_eq(negative.get("info_values", []), [7]) and int(negative.get("info_total", -1)) == 7
	var shape: Dictionary = state.source_sector_remove_item_state(false, false, false, [0, 0, 0], 0, 15, [0, 0, 0], 0, 100, 2, 6, 3)
	proof["sector_remove_item_seq_shape"] = _arr_eq(shape.get("seq", {}).get("values", []), [0, 0, -6]) and int(shape.get("seq", {}).get("total", 0)) == -6
	var no_base: Dictionary = state.source_sector_remove_item_state(false, false, true, [7], 7, 15, [2], 2, 100, 0, 5, 1)
	proof["sector_remove_item_no_base_noop"] = _arr_eq(no_base.get("info_values", []), [2]) and no_base.get("save_info") == false
	var no_core: Dictionary = state.source_sector_remove_item_state(true, true, false, [7], 7, 15, [2], 2, 100, 0, 5, 1)
	proof["sector_remove_item_played_no_core_noop"] = _arr_eq(no_core.get("core_values", []), [7]) and _arr_eq(no_core.get("info_values", []), [2]) and no_core.get("save_info") == false
	var checked: Dictionary = state.source_sector_remove_item_state(false, true, false, [0], 0, 15, [2], 2, 10, 0, 5, 1)
	proof["sector_remove_item_info_check_negative"] = _arr_eq(checked.get("info_values", []), [0]) and int(checked.get("info_total", 0)) == -3 and checked.get("save_info") == true
	var zero: Dictionary = state.source_sector_remove_item_state(false, true, false, [0], 0, 15, [2], 2, 10, 0, 0, 1)
	proof["sector_remove_item_zero_amount_still_saves"] = _arr_eq(zero.get("info_values", []), [2]) and int(zero.get("info_total", -1)) == 2 and zero.get("save_info") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorRemoveItemProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
