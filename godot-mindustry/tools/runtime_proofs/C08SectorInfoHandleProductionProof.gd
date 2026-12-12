extends Node

const state := preload("res://src/game/SourceSectorInfoState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SectorInfo.handleProduction(Item, int) (N2716): core/src/mindustry/game/SectorInfo.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	proof["production_null_allocates_and_adds"] = state.source_sector_info_handle_production_state([], 3, 0, 7).get("production_deltas") == [7, 0, 0]
	proof["production_existing_accumulates"] = state.source_sector_info_handle_production_state([5, 5], 2, 1, -9).get("production_deltas") == [5, -4]
	var src: Array = [3, 4]
	var mutated: Dictionary = state.source_sector_info_handle_production_state(src, 2, 0, 10)
	proof["production_input_not_mutated"] = src == [3, 4] and mutated.get("production_deltas") == [13, 4]
	proof["production_int32_wrap"] = state.source_sector_info_handle_production_state([2147483640], 1, 0, 100).get("production_deltas") == [-2147483556]
	var neg: Dictionary = state.source_sector_info_handle_production_state([1, 2], 2, -1, 1)
	proof["production_negative_id_throws"] = neg.get("throws") == true and neg.get("production_deltas") == [1, 2]
	var zero: Dictionary = state.source_sector_info_handle_production_state([], 0, 0, 1)
	proof["production_null_zero_items_throws"] = zero.get("throws") == true and zero.get("production_deltas") == []
	var noop: Dictionary = state.source_sector_info_handle_production_state([3, 4], 2, 1, 0)
	proof["production_amount_zero_no_change"] = noop.get("production_deltas") == [3, 4] and noop.get("throws") == false
	proof["production_two_keys"] = noop.size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorInfoHandleProductionProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
