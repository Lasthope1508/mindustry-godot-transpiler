extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Liquid.setStats() (N2686, core/src/mindustry/type/Liquid.java:162-168)
	var basic: Array = state.source_liquid_set_stats_state(0.5, 0.25, 0.75, 0.375, 0.625).get("stats")
	proof["liquid_set_stats_basic_rows"] = basic == [["percent", "Stat.explosiveness", 0.5], ["percent", "Stat.flammability", 0.25], ["percent", "Stat.temperature", 0.75], ["percent", "Stat.heatCapacity", 0.375], ["percent", "Stat.viscosity", 0.625]]
	var zeros: Array = state.source_liquid_set_stats_state(0.0, 0.0, 0.0, 0.0, 0.0).get("stats")
	proof["liquid_set_stats_zero_values_still_listed"] = zeros.size() == 5 and zeros[2][2] == 0.0 and zeros[4][1] == "Stat.viscosity"
	var raw: Array = state.source_liquid_set_stats_state(0.0, 0.0, 0.999, 0.0, 0.0).get("stats")
	proof["liquid_set_stats_raw_percent_value"] = raw[2][2] == 0.999
	var neg: Array = state.source_liquid_set_stats_state(0.0, 0.0, -0.5, 0.0, 0.0).get("stats")
	proof["liquid_set_stats_negative_temperature_kept"] = neg[2][2] == -0.5
	proof["liquid_set_stats_row_count"] = basic.size() == 5
	proof["liquid_set_stats_order"] = basic[0][1] == "Stat.explosiveness" and basic[3][1] == "Stat.heatCapacity" and basic[4][1] == "Stat.viscosity"
	proof["liquid_set_stats_kinds_percent"] = basic.all(func(row): return row[0] == "percent" and row.size() == 3)
	proof["liquid_set_stats_values_float"] = basic.all(func(row): return typeof(row[2]) == TYPE_FLOAT)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LiquidSetStatsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
