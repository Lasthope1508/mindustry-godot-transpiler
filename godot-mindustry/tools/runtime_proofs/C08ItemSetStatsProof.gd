extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Item.setStats() (N2686, core/src/mindustry/type/Item.java:106-111)
	var basic: Array = state.source_item_set_stats_state(0.5, 0.25, 0.125, 0.75).get("stats")
	proof["item_set_stats_basic_rows"] = basic == [["percent", "Stat.explosiveness", 0.5], ["percent", "Stat.flammability", 0.25], ["percent", "Stat.radioactivity", 0.125], ["percent", "Stat.charge", 0.75]]
	var zeros: Array = state.source_item_set_stats_state(0.0, 0.0, 0.0, 0.0).get("stats")
	proof["item_set_stats_zero_values_still_listed"] = zeros.size() == 4 and zeros[0][2] == 0.0 and zeros[3][1] == "Stat.charge"
	var raw: Array = state.source_item_set_stats_state(0.999, 0.0, 0.0, 0.0).get("stats")
	proof["item_set_stats_raw_percent_value"] = raw[0][2] == 0.999
	var neg: Array = state.source_item_set_stats_state(-0.5, 0.0, 0.0, -1.25).get("stats")
	proof["item_set_stats_negative_kept"] = neg[0][2] == -0.5 and neg[3][2] == -1.25
	var over: Array = state.source_item_set_stats_state(2.5, 0.0, 0.0, 0.0).get("stats")
	proof["item_set_stats_above_one_kept"] = over[0][2] == 2.5
	proof["item_set_stats_row_count"] = basic.size() == 4
	proof["item_set_stats_kinds_percent"] = basic.all(func(row): return row[0] == "percent" and row.size() == 3)
	proof["item_set_stats_values_float"] = basic.all(func(row): return typeof(row[2]) == TYPE_FLOAT)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemSetStatsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
