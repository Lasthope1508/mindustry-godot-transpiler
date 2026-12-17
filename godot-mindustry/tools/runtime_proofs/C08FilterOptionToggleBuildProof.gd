extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var on: Dictionary = state.source_filter_option_toggle_build_state("walls", true)
	var off: Dictionary = state.source_filter_option_toggle_build_state("walls", false)
	proof["toggle_build_row_first"] = on.get("ops")[0] == ["table_row"]
	proof["toggle_build_check_op"] = on.get("ops")[1] == ["table_check", "@filter.option.walls", "setter", true, 5, 5, "center"]
	proof["toggle_build_set_checked_true"] = on.get("ops")[2] == ["check_set_checked", true]
	proof["toggle_build_set_checked_false"] = off.get("ops")[2] == ["check_set_checked", false]
	proof["toggle_build_changed_last"] = on.get("ops")[3] == ["check_changed", "changed"] and on.get("ops").size() == 4
	proof["toggle_build_getter_once"] = on.get("getter_evaluations") == 1 and off.get("getter_evaluations") == 1
	var other: Dictionary = state.source_filter_option_toggle_build_state("ores", true)
	proof["toggle_build_name_prefix"] = other.get("ops")[1][1] == "@filter.option.ores"
	proof["toggle_build_keys"] = on.keys() == ["ops", "getter_evaluations"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FilterOptionToggleBuildProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
