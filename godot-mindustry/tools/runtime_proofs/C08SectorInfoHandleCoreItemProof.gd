extends Node

const state := preload("res://src/game/SourceSectorInfoState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SectorInfo.handleCoreItem(Item, int) (N2716): core/src/mindustry/game/SectorInfo.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	proof["core_item_null_allocates_and_adds"] = state.source_sector_info_handle_core_item_state([], 4, 2, 5).get("core_deltas") == [0, 0, 5, 0]
	proof["core_item_existing_accumulates"] = state.source_sector_info_handle_core_item_state([1, 2, 3], 3, 0, -4).get("core_deltas") == [-3, 2, 3]
	var src: Array = [1, 2]
	var mutated: Dictionary = state.source_sector_info_handle_core_item_state(src, 2, 1, 7)
	proof["core_item_input_not_mutated"] = src == [1, 2] and mutated.get("core_deltas") == [1, 9]
	proof["core_item_int32_wrap_positive"] = state.source_sector_info_handle_core_item_state([2147483647], 1, 0, 1).get("core_deltas") == [-2147483648]
	proof["core_item_int32_wrap_negative"] = state.source_sector_info_handle_core_item_state([-2147483648], 1, 0, -1).get("core_deltas") == [2147483647]
	var oob: Dictionary = state.source_sector_info_handle_core_item_state([1, 2], 2, 5, 1)
	proof["core_item_oob_throws"] = oob.get("throws") == true and oob.get("core_deltas") == [1, 2]
	var null_oob: Dictionary = state.source_sector_info_handle_core_item_state([], 2, 7, 1)
	proof["core_item_null_oob_allocates_then_throws"] = null_oob.get("throws") == true and null_oob.get("core_deltas") == [0, 0]
	var ok: Dictionary = state.source_sector_info_handle_core_item_state([0], 1, 0, 0)
	proof["core_item_two_keys"] = ok.size() == 2 and ok.get("throws") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorInfoHandleCoreItemProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
