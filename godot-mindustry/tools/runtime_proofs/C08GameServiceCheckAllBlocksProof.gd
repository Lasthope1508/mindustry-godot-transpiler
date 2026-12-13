extends Node

const state := preload("res://src/game/SourceGameServiceState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var blocks: Array = ["conveyor", "router", "junction"]
	var built: Array = ["junction", "conveyor", "router", "extra"]
	var r: Dictionary = state.source_game_service_check_all_blocks_state("allBlocksSerpulo", false, false, blocks, built, true, true, false, "bob")
	proof["check_all_built_completes"] = r.get("all_built") == true and r.get("complete_called") == true and r.get("calls") == [["complete_achievement", "allBlocksSerpulo"], ["store_stats"]] and r.get("scanned") == 3
	var partial: Dictionary = state.source_game_service_check_all_blocks_state("allBlocksSerpulo", false, false, blocks, ["conveyor"], true, true, false, "bob")
	proof["check_missing_block_no_complete"] = partial.get("all_built") == false and partial.get("complete_called") == false and partial.get("calls") == []
	proof["check_missing_list_order"] = partial.get("missing") == ["router", "junction"]
	proof["check_scanned_short_circuit"] = partial.get("scanned") == 2
	var empty: Dictionary = state.source_game_service_check_all_blocks_state("allBlocksSerpulo", false, false, [], [], true, true, false, "bob")
	proof["check_empty_blocks_completes"] = empty.get("all_built") == true and empty.get("complete_called") == true and empty.get("scanned") == 0
	var done: Dictionary = state.source_game_service_check_all_blocks_state("allBlocksSerpulo", true, false, blocks, built, true, true, false, "bob")
	proof["check_already_achieved_no_calls"] = done.get("complete_called") == true and done.get("calls") == [] and done.get("completed") == true
	var guarded: Dictionary = state.source_game_service_check_all_blocks_state("allBlocksSerpulo", false, false, blocks, built, true, true, true, "bob")
	proof["check_console_guard_blocks"] = guarded.get("blocked_by_console") == true and guarded.get("calls") == []
	proof["check_input_unmutated"] = blocks.size() == 3 and built.size() == 4 and blocks[0] == "conveyor"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GameServiceCheckAllBlocksProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
