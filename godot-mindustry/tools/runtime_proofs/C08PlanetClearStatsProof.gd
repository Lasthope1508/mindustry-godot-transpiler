extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Planet.clearStats() (N2746, core/src/mindustry/type/Planet.java)
	var stats: Dictionary = {"wins": 2}
	var parent: Dictionary = state.source_planet_clear_stats_state("serpulo", {"is_same": false}, stats)
	proof["planet_clear_stats_parent_op"] = parent.get("settings_ops")[0].get("op") == "parent_clear_stats"
	proof["planet_clear_stats_parent_identity"] = is_same(parent.get("campaign_stats"), stats)
	var own: Dictionary = state.source_planet_clear_stats_state("serpulo", null, stats)
	proof["planet_clear_stats_null_fresh"] = not is_same(own.get("campaign_stats"), stats) and own.get("campaign_stats") == {}
	proof["planet_clear_stats_null_key"] = own.get("settings_ops")[0].get("key") == "serpulo-campaign-stats"
	proof["planet_clear_stats_null_value_identity"] = is_same(own.get("settings_ops")[0].get("value"), own.get("campaign_stats"))
	var self_parent: Dictionary = state.source_planet_clear_stats_state("erekir", {"is_same": true}, stats)
	proof["planet_clear_stats_self_fresh"] = not is_same(self_parent.get("campaign_stats"), stats) and self_parent.get("settings_ops")[0].get("key") == "erekir-campaign-stats"
	proof["planet_clear_stats_empty_name"] = state.source_planet_clear_stats_state("", null, stats).get("settings_ops")[0].get("key") == "-campaign-stats"
	proof["planet_clear_stats_single_op"] = own.get("settings_ops").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetClearStatsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
