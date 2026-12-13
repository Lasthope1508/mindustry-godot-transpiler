extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Planet.saveStats() (N2746, core/src/mindustry/type/Planet.java)
	var stats: Dictionary = {"wins": 2}
	var parent: Dictionary = state.source_planet_save_stats_state("serpulo", {"is_same": false}, stats)
	proof["planet_save_stats_parent_op"] = parent.get("settings_ops")[0].get("op") == "parent_save_stats"
	proof["planet_save_stats_parent_single"] = parent.get("settings_ops").size() == 1
	var own: Dictionary = state.source_planet_save_stats_state("serpulo", null, stats)
	proof["planet_save_stats_null_key"] = own.get("settings_ops")[0].get("key") == "serpulo-campaign-stats"
	proof["planet_save_stats_null_identity"] = is_same(own.get("settings_ops")[0].get("value"), stats)
	var self_parent: Dictionary = state.source_planet_save_stats_state("erekir", {"is_same": true}, stats)
	proof["planet_save_stats_self_key"] = self_parent.get("settings_ops")[0].get("key") == "erekir-campaign-stats"
	proof["planet_save_stats_self_op"] = self_parent.get("settings_ops")[0].get("op") == "put_json"
	proof["planet_save_stats_empty_name"] = state.source_planet_save_stats_state("", null, stats).get("settings_ops")[0].get("key") == "-campaign-stats"
	proof["planet_save_stats_op_shape"] = own.get("settings_ops")[0].keys() == ["op", "key", "value"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetSaveStatsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
